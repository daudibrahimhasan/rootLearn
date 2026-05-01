# Database Schema: rootLearn

The MVP can use JSON files. The same schema can later be moved to SQLite or Postgres.

## Entity Relationship Overview

```mermaid
erDiagram
    STUDENT ||--o{ STUDENT_PROFILE : has
    STUDENT ||--o{ DIAGNOSTIC_RESULT : completes
    STUDENT ||--o{ PRACTICE_ATTEMPT : attempts
    CURRICULUM_CONTENT ||--o{ QUESTION_BANK : supports
    STUDENT_PROFILE }o--|| TOPIC : tracks
    MISCONCEPTION ||--o{ PRACTICE_ATTEMPT : detected_in

    STUDENT {
        string student_id PK
        string name
        int official_class
        string language
        string created_at
    }

    TOPIC {
        string topic_id PK
        string subject
        string topic_name
        int recommended_class
        string prerequisite_topics
    }

    STUDENT_PROFILE {
        string profile_id PK
        string student_id FK
        string topic_id FK
        int mastery_score
        string status
        string detected_misconceptions
        string updated_at
    }

    CURRICULUM_CONTENT {
        string content_id PK
        int class_level
        string subject
        string topic_id FK
        string title
        string content_bn
        string content_en
        string source
    }

    QUESTION_BANK {
        string question_id PK
        string topic_id FK
        int class_level
        string question_text
        string correct_answer
        string misconception_pattern
        string difficulty
    }

    DIAGNOSTIC_RESULT {
        string result_id PK
        string student_id FK
        string question_id FK
        string answer
        boolean is_correct
        string misconception_id FK
        string created_at
    }

    PRACTICE_ATTEMPT {
        string attempt_id PK
        string student_id FK
        string topic_id FK
        string question
        string student_answer
        boolean is_correct
        string feedback
        string created_at
    }

    MISCONCEPTION {
        string misconception_id PK
        string topic_id FK
        string pattern_name
        string explanation_bn
        string repair_strategy_bn
    }
```

## Tables / Collections

### students
```sql
CREATE TABLE students (
    student_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    official_class INTEGER NOT NULL,
    language TEXT DEFAULT 'Bangla',
    created_at TEXT NOT NULL
);
```

### topics
```sql
CREATE TABLE topics (
    topic_id TEXT PRIMARY KEY,
    subject TEXT NOT NULL,
    topic_name TEXT NOT NULL,
    recommended_class INTEGER,
    prerequisite_topics TEXT
);
```

### student_profiles
```sql
CREATE TABLE student_profiles (
    profile_id TEXT PRIMARY KEY,
    student_id TEXT NOT NULL,
    topic_id TEXT NOT NULL,
    mastery_score INTEGER DEFAULT 0,
    status TEXT,
    detected_misconceptions TEXT,
    updated_at TEXT,
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(topic_id) REFERENCES topics(topic_id)
);
```

### curriculum_content
```sql
CREATE TABLE curriculum_content (
    content_id TEXT PRIMARY KEY,
    class_level INTEGER NOT NULL,
    subject TEXT NOT NULL,
    topic_id TEXT NOT NULL,
    title TEXT NOT NULL,
    content_bn TEXT NOT NULL,
    content_en TEXT,
    source TEXT,
    FOREIGN KEY(topic_id) REFERENCES topics(topic_id)
);
```

### question_bank
```sql
CREATE TABLE question_bank (
    question_id TEXT PRIMARY KEY,
    topic_id TEXT NOT NULL,
    class_level INTEGER,
    question_text TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    misconception_pattern TEXT,
    difficulty TEXT,
    FOREIGN KEY(topic_id) REFERENCES topics(topic_id)
);
```

### misconceptions
```sql
CREATE TABLE misconceptions (
    misconception_id TEXT PRIMARY KEY,
    topic_id TEXT NOT NULL,
    pattern_name TEXT NOT NULL,
    explanation_bn TEXT NOT NULL,
    repair_strategy_bn TEXT NOT NULL,
    FOREIGN KEY(topic_id) REFERENCES topics(topic_id)
);
```

## Sample Student Profile JSON

```json
{
  "student_id": "rafi_demo",
  "name": "Rafi",
  "official_class": 7,
  "language": "Bangla",
  "profile": {
    "fractions": {
      "mastery_score": 35,
      "status": "gap",
      "misconceptions": ["adds numerator and denominator directly"]
    },
    "decimals": {
      "mastery_score": 50,
      "status": "developing",
      "misconceptions": ["compares decimal digits incorrectly"]
    },
    "simple_equations": {
      "mastery_score": 60,
      "status": "developing",
      "misconceptions": ["forgets inverse operation"]
    },
    "algebra": {
      "mastery_score": 25,
      "status": "not ready",
      "misconceptions": []
    }
  }
}
```
