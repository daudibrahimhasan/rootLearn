import json
import os
import re
from pathlib import Path
from typing import Dict, List, Tuple

import requests
import streamlit as st

APP_DIR = Path(__file__).parent
DATA_DIR = APP_DIR / "data"

TOPIC_LABELS = {
    "fractions": "Fractions / ভগ্নাংশ",
    "decimals": "Decimals / দশমিক",
    "simple_equations": "Simple Equations / সহজ সমীকরণ",
    "algebra": "Algebra / বীজগণিত",
    "word_problems": "Word Problems / কথার অঙ্ক",
}

TOPIC_ORDER = ["fractions", "decimals", "simple_equations", "algebra", "word_problems"]


def load_json(name: str):
    with open(DATA_DIR / name, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize(text: str) -> str:
    return re.sub(r"\s+", "", text.lower().strip())


def detect_topic(question: str) -> str:
    q = question.lower()
    if any(x in q for x in ["fraction", "ভগ্নাংশ", "1/2", "1/4"]):
        return "fractions"
    if any(x in q for x in ["decimal", "দশমিক", "0."]):
        return "decimals"
    if any(x in q for x in ["equation", "সমীকরণ", "x +", "x+"]):
        return "simple_equations"
    if any(x in q for x in ["algebra", "বীজগণিত", "2x", "3x"]):
        return "algebra"
    if any(x in q for x in ["word", "story", "কথার", "গল্প"]):
        return "word_problems"
    return "algebra"


def retrieve_curriculum(topic_id: str, curriculum: List[dict]) -> dict:
    for item in curriculum:
        if item["topic_id"] == topic_id:
            return item
    return curriculum[0]


def score_diagnostic(answers: Dict[str, str], questions: List[dict]) -> Tuple[Dict[str, dict], List[str]]:
    profile = {}
    notes = []
    for q in questions:
        topic = q["topic_id"]
        ans = normalize(answers.get(q["question_id"], ""))
        correct = normalize(q["correct_answer"])
        misconception = normalize(q.get("misconception_answer", ""))

        if ans == correct:
            score = 80
            status = "Strong"
            misconceptions = []
        elif ans and misconception and ans == misconception:
            score = 35
            status = "Gap"
            misconceptions = [q["misconception"]]
            notes.append(f"{TOPIC_LABELS[topic]}: {q['misconception']}")
        elif ans:
            score = 45
            status = "Developing"
            misconceptions = ["needs review"]
        else:
            score = 20
            status = "Unknown"
            misconceptions = ["skipped diagnostic question"]

        profile[topic] = {
            "mastery_score": score,
            "status": status,
            "misconceptions": misconceptions,
            "class_level": q["class_level"],
        }
    return profile, notes


def weakest_prerequisite(profile: Dict[str, dict], target_topic: str) -> str:
    prereqs = {
        "algebra": ["fractions", "decimals", "simple_equations"],
        "simple_equations": ["fractions"],
        "word_problems": ["simple_equations"],
    }
    candidates = prereqs.get(target_topic, [])
    if not candidates:
        return target_topic
    weakest = min(candidates, key=lambda t: profile.get(t, {"mastery_score": 100})["mastery_score"])
    if profile.get(weakest, {"mastery_score": 100})["mastery_score"] < 60:
        return weakest
    return target_topic


def ollama_generate(prompt: str) -> str | None:
    if os.getenv("USE_OLLAMA", "false").lower() != "true":
        return None
    model = os.getenv("OLLAMA_MODEL", "gemma4:latest")
    try:
        r = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": model, "prompt": prompt, "stream": False},
            timeout=30,
        )
        r.raise_for_status()
        return r.json().get("response")
    except Exception as e:
        return f"[Ollama unavailable: {e}]"


def fallback_tutor(question: str, topic: str, teaching_topic: str, profile: Dict[str, dict], source: dict) -> str:
    gap = profile.get(teaching_topic, {})
    misconception = ", ".join(gap.get("misconceptions", [])) or "no major misconception detected"

    if teaching_topic != topic:
        intro = (
            f"তুমি {TOPIC_LABELS[topic]} শিখতে চাইছো, কিন্তু তোমার Learning Gap Map দেখাচ্ছে "
            f"আগে {TOPIC_LABELS[teaching_topic]} একটু শক্ত করা দরকার।"
        )
    else:
        intro = f"চলো {TOPIC_LABELS[topic]} সহজভাবে বুঝি।"

    return f"""
{intro}

**সহজ ব্যাখ্যা:**
{source['content_bn']}

**তোমার জন্য বিশেষভাবে:**
Detected gap: {misconception}. তাই আমি ধাপে ধাপে এবং সহজ উদাহরণ দিয়ে শুরু করছি।

**Mini practice:**
যদি x + 5 = 12 হয়, তাহলে x কত? আগে দুই পাশ থেকে 5 বাদ দেওয়ার কথা মনে রাখো।
"""


def generate_tutor_answer(question: str, profile: Dict[str, dict], curriculum: List[dict]) -> Tuple[str, dict, str, str]:
    topic = detect_topic(question)
    teaching_topic = weakest_prerequisite(profile, topic)
    source = retrieve_curriculum(teaching_topic, curriculum)

    prompt = f"""
You are ShikkhaBondhu, a Bangla-first tutor for Bangladeshi students.
Student question: {question}
Detected target topic: {topic}
Recommended teaching topic: {teaching_topic}
Student profile: {json.dumps(profile, ensure_ascii=False)}
Curriculum source: {source['content_bn']}

Answer in simple Bangla. Start from the student's actual level. Cite the source title.
"""
    generated = ollama_generate(prompt)
    if generated and not generated.startswith("[Ollama unavailable"):
        return generated, source, topic, teaching_topic
    return fallback_tutor(question, topic, teaching_topic, profile, source), source, topic, teaching_topic


def initialize_state():
    if "profile" not in st.session_state:
        st.session_state.profile = None
    if "student" not in st.session_state:
        st.session_state.student = {"name": "Rafi", "class": 7, "language": "Bangla"}


def render_gap_map(profile: Dict[str, dict]):
    st.subheader("Learning Gap Map")
    for topic in TOPIC_ORDER:
        item = profile.get(topic, {"mastery_score": 0, "status": "Unknown", "misconceptions": []})
        st.progress(item["mastery_score"] / 100, text=f"{TOPIC_LABELS[topic]} - {item['mastery_score']}% ({item['status']})")
        if item.get("misconceptions"):
            st.caption("Misconception: " + "; ".join(item["misconceptions"]))


def main():
    st.set_page_config(page_title="ShikkhaBondhu", page_icon="📚", layout="wide")
    initialize_state()
    curriculum = load_json("curriculum.json")
    questions = load_json("questions.json")

    st.title("📚 ShikkhaBondhu")
    st.write("Bangla-first learning-gap tutor: teaches from where the student actually is.")

    tab1, tab2, tab3 = st.tabs(["Student Tutor", "Teacher Dashboard", "About Tech"])

    with tab1:
        col_a, col_b = st.columns([1, 2])
        with col_a:
            st.header("Student Setup")
            name = st.text_input("Student name", st.session_state.student["name"])
            student_class = st.selectbox("Official class", [5, 6, 7, 8], index=2)
            language = st.selectbox("Language", ["Bangla", "English"], index=0)
            st.session_state.student = {"name": name, "class": student_class, "language": language}

            st.header("Diagnostic Quiz")
            answers = {}
            with st.form("diagnostic"):
                for q in questions:
                    answers[q["question_id"]] = st.text_input(q["question_text"], key=q["question_id"])
                submitted = st.form_submit_button("Create Learning Gap Map")
            if submitted:
                profile, notes = score_diagnostic(answers, questions)
                st.session_state.profile = profile
                st.success("Learning Gap Map created.")
                if notes:
                    st.info("Detected: " + " | ".join(notes))

        with col_b:
            if st.session_state.profile is None:
                st.warning("Complete the diagnostic quiz first. Tip: try answers like 2/6, 0.5, 17, 8, 12 to show gap detection.")
            else:
                st.header(f"{st.session_state.student['name']}'s Profile")
                render_gap_map(st.session_state.profile)

                st.header("Ask ShikkhaBondhu")
                q = st.text_area("Ask a question", "2x + 3 = 11 kivabe solve korbo?")
                if st.button("Ask Tutor"):
                    answer, source, topic, teaching_topic = generate_tutor_answer(q, st.session_state.profile, curriculum)
                    st.markdown(answer)
                    with st.expander("Trust Panel"):
                        st.write(f"Target topic: **{TOPIC_LABELS[topic]}**")
                        st.write(f"Teaching topic selected: **{TOPIC_LABELS[teaching_topic]}**")
                        st.write(f"Source: **{source['source']} - {source['title']}**")
                        st.write("Grounding: curriculum note retrieved before answer generation")

    with tab2:
        st.header("Teacher Dashboard - Demo Class 7 Math")
        demo = {
            "Fractions": 68,
            "Decimal comparison": 52,
            "Simple equations": 47,
            "Word problems": 44,
            "Algebra readiness": 61,
        }
        for topic, weak in demo.items():
            st.progress(weak / 100, text=f"{topic}: {weak}% students need review")
        if st.button("Generate Worksheet"):
            st.markdown("""
### Suggested Worksheet
1. 1/2 + 1/4 = ?
2. 2/3 + 1/6 = ?
3. Which is bigger: 0.5 or 0.75?
4. Solve: x + 5 = 12
5. Solve: 2x + 3 = 11

**Teacher note:** Start with fraction denominators before algebra.
""")

    with tab3:
        st.header("Technical Architecture")
        st.markdown("""
- **Curriculum RAG:** retrieves class/topic notes before generating explanations.
- **Learning Gap Map:** stores topic mastery and misconceptions.
- **Adaptive Tutor:** chooses prerequisite topic when the student is not ready.
- **Gemma 4 integration:** optional local Ollama call using `USE_OLLAMA=true`.
- **Fallback mode:** deterministic demo works without internet or model setup.
- **Privacy:** synthetic profile data only; designed for local-first storage.
""")


if __name__ == "__main__":
    main()
