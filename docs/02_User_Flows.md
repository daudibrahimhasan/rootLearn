# User Flows: rootLearn

## Flow 1: Student Diagnostic and Learning Gap Map

```mermaid
flowchart TD
    A[Student opens app] --> B[Enter name, class, subject, language]
    B --> C[Start diagnostic quiz]
    C --> D[Answer 5-8 questions]
    D --> E[Gap Detector scores topics]
    E --> F[Create Learning Gap Map]
    F --> G[Recommend next lesson]
```

### Acceptance Criteria
- Student can complete diagnostic in under 3 minutes.
- System outputs topic mastery scores.
- System identifies at least one gap or confirms readiness.

## Flow 2: Adaptive Tutoring

```mermaid
flowchart TD
    A[Student asks question] --> B[Intent and topic detection]
    B --> C[Check Learning Gap Map]
    C --> D[Retrieve class notes from curriculum DB]
    D --> E[Gemma Tutor generates answer]
    E --> F[Show simple Bangla explanation]
    F --> G[Show source and trust panel]
    G --> H[Ask mini-practice question]
    H --> I[Update mastery profile]
```

### Example
Student: "2x + 3 = 11 kivabe solve korbo?"

If profile shows weak inverse operation, the app first teaches the balance method before solving algebra.

## Flow 3: Misconception Repair

```mermaid
flowchart TD
    A[Student answers practice question] --> B[Check answer]
    B --> C{Correct?}
    C -->|Yes| D[Increase mastery]
    C -->|No| E[Detect misconception]
    E --> F[Explain mistake gently]
    F --> G[Give easier example]
    G --> H[Ask another practice question]
```

### Example
Question: 1/2 + 1/4 = ?
Student answer: 2/6
Detected misconception: Student added numerator and denominator directly.

## Flow 4: Teacher Dashboard

```mermaid
flowchart TD
    A[Teacher opens dashboard] --> B[Select class and subject]
    B --> C[View common weak topics]
    C --> D[Generate worksheet]
    D --> E[Export or copy worksheet]
```

### Acceptance Criteria
- Teacher can see class-wide weak topics.
- Teacher can generate worksheet based on top gaps.

## Flow 5: Offline / Local Mode

```mermaid
flowchart TD
    A[School or NGO device] --> B[Local curriculum database]
    B --> C[Local vector/retrieval index]
    C --> D[Local Gemma via Ollama / llama.cpp / LiteRT]
    D --> E[Student tutor without constant internet]
```

### Acceptance Criteria
- Demo can run with sample data locally.
- Architecture supports local model routing.
