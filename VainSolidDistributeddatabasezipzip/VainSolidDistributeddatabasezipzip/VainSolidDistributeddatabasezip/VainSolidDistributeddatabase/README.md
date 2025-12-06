# JNTU EduAssist AI

A multilingual AI educational assistant for JNTU-H university students.

## Features

### Phase 1 (Current - MVP)
- Course selection interface (Degree, Branch, Year, Semester)
- Language selector (English, Telugu, Tenglish, Hinglish, Urdu)
- Keyword-based Q&A for Python Programming
- Google Drive links for study materials
- Chat interface with conversation history

### Phase 2 (Coming Soon)
- ChromaDB vector storage for semantic search
- Sentence-transformers embeddings
- Full multilingual translation support
- 5-10 subjects across branches

### Phase 3 (Future)
- Voice input support
- Practice question generator
- All subjects and branches

## Running on Google Colab

```python
# Install dependencies
!pip install streamlit sentence-transformers chromadb googletrans==4.0.0-rc1

# Clone or upload the project files
# Make sure you have: app.py, courses.json, knowledge_base.json

# Run with ngrok for public access
!pip install pyngrok
from pyngrok import ngrok

# Start the Streamlit app
!streamlit run app.py &

# Get public URL
public_url = ngrok.connect(8501)
print(f"Access your app at: {public_url}")
```

## Running Locally

```bash
# Install dependencies
pip install streamlit

# Run the application
streamlit run app.py --server.port 5000
```

## Project Structure

```
jntu-eduassist/
├── app.py              # Main Streamlit application
├── courses.json        # Course metadata and links
├── knowledge_base.json # Q&A knowledge base
├── add_subject.py      # Script to add new subjects
└── README.md           # This file
```

## Adding New Subjects

Use the `add_subject.py` script to add new subjects and their Q&A content:

```bash
python add_subject.py
```

## Customizing Google Drive Links

Edit `courses.json` to update the Google Drive links for your study materials:

```json
{
  "python_programming": {
    "syllabus_link": "YOUR_GOOGLE_DRIVE_LINK",
    "notes_link": "YOUR_GOOGLE_DRIVE_LINK",
    "previous_papers_link": "YOUR_GOOGLE_DRIVE_LINK"
  }
}
```

## Technical Requirements

- Python 3.8+
- 12GB RAM (for Phase 2 with ML models)
- T4 GPU (optional, for faster inference in Phase 2)
- 112GB disk storage (for model caching)

## Supported Courses

### B.Tech
- Computer Science Engineering (CSE)
- Electronics & Communication (ECE)
- Electrical & Electronics (EEE)
- Mechanical Engineering
- Civil Engineering

### B.Pharmacy
- Pharmacy

### Diploma
- Computer Science
- Electronics & Communication
- Mechanical Engineering

## License

This project is for educational purposes only.
