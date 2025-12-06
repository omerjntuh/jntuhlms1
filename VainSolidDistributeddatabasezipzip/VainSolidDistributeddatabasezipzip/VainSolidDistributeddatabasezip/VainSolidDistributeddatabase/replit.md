# JNTU EduAssist AI

## Overview
A multilingual AI educational assistant for JNTU-H university students. This application helps students get answers about their coursework, retrieve study materials, and learn in their preferred language.

## Current State: Phase 1 MVP (Complete)
- Course selection interface with cascading dropdowns
- Language selector (English, Telugu, Tenglish, Hinglish, Urdu)
- Keyword-based Q&A for Python Programming subject
- Google Drive links for study materials
- Chat interface with conversation history

## Project Architecture

### File Structure
```
/
├── app.py              # Main Streamlit application
├── courses.json        # Course metadata (degrees, branches, subjects, links)
├── knowledge_base.json # Q&A content with keywords and answers
├── add_subject.py      # CLI tool to add new subjects/topics
├── colab_runner.py     # Script for Google Colab deployment
├── README.md           # Documentation
└── .streamlit/
    └── config.toml     # Streamlit server configuration
```

### Key Components

1. **Course Selection System**
   - Cascading dropdowns: Degree → Branch → Year → Semester
   - Dynamically loads subjects based on selection
   - Supports: B.Tech, B.Pharmacy, Diploma

2. **Knowledge Base**
   - JSON-based topic storage
   - Keyword matching for Q&A
   - Python Programming fully documented (13 topics)

3. **Chat Interface**
   - Session-based message history
   - Language detection (basic patterns)
   - Study material links in responses

## Development Guidelines

### Adding New Subjects
Use `add_subject.py` CLI tool or manually edit:
1. `courses.json` - Add subject metadata and links
2. `knowledge_base.json` - Add Q&A content with keywords

### Language Support
- Phase 1: English only (with UI for other languages)
- Phase 2: Add googletrans for translation

### Extending Q&A
Add topics to `knowledge_base.json`:
```json
{
  "subject_key": {
    "topic_key": {
      "keywords": ["keyword1", "keyword2"],
      "answer": "Detailed answer with markdown formatting..."
    }
  }
}
```

## Recent Changes
- December 6, 2025: Initial Phase 1 MVP implementation
  - Created Streamlit app with course selection
  - Built knowledge base for Python Programming
  - Added chat interface with keyword matching
  - Created helper scripts for Colab deployment

## User Preferences
- No emojis unless requested
- Clear, educational responses
- Code examples in answers where relevant

## Next Steps (Phase 2)
- Implement ChromaDB vector storage
- Add sentence-transformers embeddings
- Enable multilingual translation
- Add more subjects across branches
