# JNTU EduAssist AI

## Overview

JNTU EduAssist is a multilingual AI educational assistant designed specifically for JNTU-H university students. The application helps students access course-specific Q&A content, retrieve study materials through Google Drive links, and learn in their preferred language. The system currently supports B.Tech, B.Pharmacy, and Diploma programs across multiple branches and years.

The application is built with a phased approach:
- **Phase 1 (Current MVP)**: Keyword-based Q&A for Python Programming with multilingual support
- **Phase 2 (Planned)**: ChromaDB vector storage with semantic search capabilities
- **Phase 3 (Future)**: Voice input and practice question generation

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture

**Technology Choice**: Streamlit web framework
- **Rationale**: Rapid prototyping, built-in session management, easy deployment to Google Colab
- **UI Components**: 
  - Cascading dropdown menus for course selection (Degree → Branch → Year → Semester → Subject)
  - Language selector supporting 5 languages (English, Telugu, Tenglish, Hinglish, Urdu)
  - Chat interface with persistent conversation history
- **Styling**: Custom CSS with dark theme, gradient headers, and Inter font family for modern appearance
- **Pros**: Fast development, minimal boilerplate, session state management
- **Cons**: Limited customization compared to React/Vue, requires Python backend

### Backend Architecture

**Knowledge Retrieval System**: Two-phase approach
- **Phase 1 (Current)**: Keyword-based matching
  - Simple JSON structure with keywords arrays mapped to answers
  - Pattern matching against user queries (case-insensitive, partial matches)
  - **Rationale**: Fast implementation for MVP, no external dependencies, predictable results
  - **Pros**: Fast, deterministic, easy to debug
  - **Cons**: Limited semantic understanding, requires exact keyword matches

- **Phase 2 (Planned)**: Semantic search with embeddings
  - ChromaDB vector database with DefaultEmbeddingFunction
  - Cosine similarity search for semantic matching
  - **Rationale**: Better understanding of natural language queries, more flexible than keyword matching
  - **Alternatives Considered**: Pinecone (rejected due to external dependency), FAISS (rejected due to complexity)
  - **Pros**: Understands query intent, handles paraphrasing
  - **Cons**: Requires embedding generation, more resource-intensive

**Content Management**: JSON-based file storage
- `courses.json`: Course metadata hierarchy (degrees → branches → years → semesters → subjects)
- `knowledge_base.json`: Q&A content with keywords and formatted answers
- **Rationale**: No database setup required, version control friendly, easy manual editing
- **Pros**: Simple, portable, human-readable
- **Cons**: Not scalable beyond a few thousand entries, no concurrent write protection

**CLI Tooling**: Administrative scripts
- `add_subject.py`: Interactive CLI for adding new subjects and Q&A content
- **Rationale**: Simplifies content management for non-technical administrators
- **Pros**: Guided workflow, validation, consistent formatting
- **Cons**: Single-user, no audit trail

### Data Storage Solutions

**Current State**: File-based JSON storage
- No traditional database used in Phase 1
- All data stored in structured JSON files in repository
- Session state managed by Streamlit's built-in session management

**Planned State**: ChromaDB vector database
- Local persistent storage in `./chroma_db` directory
- Embedding function: DefaultEmbeddingFunction (built-in sentence transformers)
- Collection metadata: HNSW index with cosine similarity
- **Rationale**: Self-contained, no external database server, works in Colab environment
- **Pros**: Embedded solution, no infrastructure, supports hybrid search
- **Cons**: Single-instance only, limited to local file system

### Authentication and Authorization

**Current State**: No authentication implemented
- Open access application
- **Rationale**: Educational tool for university students, no sensitive data, simplifies deployment
- **Future Consideration**: May add student ID validation in later phases

### Multilingual Support Architecture

**Translation Strategy**: Multi-tier approach
- **Phase 1**: Basic language detection through pattern matching (limited implementation)
- **Phase 2**: Google Translate API integration planned
  - **Rationale**: Supports all target languages (Telugu, Hindi, Urdu), mature API
  - **Alternatives Considered**: LibreTranslate (offline capability but lower quality)
  
**Language Support**:
- English (primary content language)
- Telugu (native language support)
- Tenglish (Telugu in Latin script - transliteration)
- Hinglish (Hindi-English mix)
- Urdu (Arabic script support)

**Design Decision**: Store content in English, translate on-demand
- **Rationale**: Single source of truth, easier content management, dynamic language switching
- **Pros**: Reduced storage, easier updates
- **Cons**: Translation API calls required, potential latency

### Deployment Architecture

**Primary Deployment**: Google Colab
- **Rationale**: Free GPU access (future use), familiar to students, no server maintenance
- **Implementation**: `colab_runner.py` with ngrok tunneling for public access
- **Pros**: Zero infrastructure cost, jupyter-style execution
- **Cons**: Temporary URLs, requires notebook to stay running

**Alternative Deployment**: Local development
- Direct Streamlit execution on port 8501
- **Use Case**: Development and testing

## External Dependencies

### Third-Party Libraries

**Core Framework**:
- `streamlit`: Web application framework for Python
  - Used for: UI rendering, session management, component library
  - Version requirements: Latest stable

**Planned Vector Search**:
- `chromadb`: Embedded vector database
  - Used for: Semantic search, embedding storage
  - Integration status: Code present, not yet active in Phase 1
- `sentence-transformers`: Transformer-based sentence embeddings
  - Model: paraphrase-multilingual-mpnet-base-v2 (planned)
  - Used for: Query and document embeddings

**Translation**:
- `googletrans==4.0.0-rc1`: Google Translate API wrapper
  - Used for: Multilingual translation (planned for Phase 2)
  - Status: Listed in dependencies, not actively used

**Deployment Tools**:
- `pyngrok`: ngrok Python wrapper
  - Used for: Creating public URLs in Colab environment
  - Required for: Google Colab deployment only

### External APIs

**Google Drive** (Content Delivery):
- Used for: Hosting study materials, syllabus PDFs, lecture notes
- Integration: Direct links embedded in `courses.json`
- Access pattern: Public sharing links, no authentication required
- **Rationale**: Free unlimited storage for educational content, familiar to students

**Google Translate API** (Planned):
- Used for: Real-time translation of responses
- Integration status: Planned for Phase 2
- Authentication: API key required (not yet configured)

### Data Sources

**Knowledge Base**:
- `knowledge_base.json`: Manually curated Q&A content
  - Current coverage: Python Programming (13 topics)
  - Structure: Topic → {keywords[], answer, optional examples/code}
  - Maintenance: Manual updates via `add_subject.py` or direct editing

**Course Metadata**:
- `courses.json`: University course structure
  - Coverage: Multiple degrees (B.Tech, B.Pharmacy, Diploma)
  - Branches: 15+ engineering branches (CSE, CE, ME, EEE, ECE, etc.)
  - Structure: Hierarchical (degree → branch → year → semester → subject)
  - Links: Google Drive URLs for materials

### Development Tools

**Python Environment**:
- Python 3.7+ required
- No virtual environment configuration in repository
- Dependencies installed via pip

**Version Control**:
- Git repository structure
- No CI/CD pipeline configured
- Manual deployment process