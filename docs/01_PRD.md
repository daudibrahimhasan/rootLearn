# PRD: rootLearn

## Product Name
**rootLearn** - A Bangla-first Gemma 4 learning-gap tutor for Bangladeshi students.

## One-Line Pitch
rootLearn detects hidden learning gaps and teaches each child from their real level, not just their school grade.

## Problem
Many students attend school but cannot afford private tutors, paid online classes, or personalized academic support. A student may be officially in Class 7, but still have missing Class 4 or Class 5 foundations. General AI chatbots answer questions broadly, but they do not reliably know the student's curriculum, language needs, or learning gaps.

## Target Users
1. **Primary:** Bangladeshi students in Classes 5-8, starting with Math.
2. **Secondary:** Teachers who need to identify common class-wide learning gaps.
3. **Tertiary:** NGOs, community centers, and low-cost schools that support underserved learners.

## Goals
- Diagnose student knowledge gaps using short diagnostic quizzes.
- Build a private Learning Gap Map for each student.
- Answer questions using curriculum-grounded retrieval.
- Explain in simple Bangla at the student's actual level.
- Detect common misconceptions and teach the missing foundation.
- Help teachers see class-wide weak topics and generate worksheets.

## Non-Goals for MVP
- Full Class 1-10 coverage.
- Real student data collection.
- Paid tutoring marketplace.
- High-stakes exam prediction.
- Replacing teachers.

## MVP Scope
Focus on **Class 5-8 Math** with five topics:
1. Fractions
2. Decimals
3. Percentages
4. Simple equations
5. Word problems

## Core Features

### 1. Student Onboarding
Student selects name, class, subject, preferred language, and confidence level.

### 2. Diagnostic Quiz
A short quiz estimates mastery for prerequisite topics. The quiz can include multiple-choice, short-answer, and step-by-step questions.

### 3. Learning Gap Map
The system creates a visual profile showing:
- strong topics
- weak topics
- estimated class-level gaps
- misconceptions
- recommended next lesson

### 4. Adaptive Tutor
When the student asks a question, the tutor checks the profile first. It then retrieves relevant curriculum notes and explains from the student's actual level.

### 5. Misconception Detection
The app detects common wrong-answer patterns such as:
- adding numerator and denominator directly in fractions
- comparing decimals digit-by-digit incorrectly
- forgetting inverse operations in equations

### 6. Practice Loop
After an explanation, the app asks one mini-question and updates the profile based on the answer.

### 7. Teacher Dashboard
Teacher sees class-wide gaps and can generate a worksheet for weak topics.

## Success Metrics
- Diagnostic quiz creates a visible Learning Gap Map.
- Student gets an answer adapted to their detected level.
- At least 3 common misconceptions are detected.
- Teacher dashboard shows common weak topics.
- Demo works without login and can be run locally.

## Safety and Privacy
- Demo uses synthetic student profiles only.
- Student profile is stored locally by default.
- The tutor avoids harmful, irrelevant, or non-academic requests.
- Answers show the curriculum source used.

## Hackathon Positioning
rootLearn is not a generic chatbot. It is a learning-gap engine for low-income Bangladeshi students who need a tutor that starts from where they are, not where the textbook assumes they are.
