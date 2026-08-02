# SecondSelf Architecture

## 1. Project Vision
SecondSelf is a personal knowledge system that turns scattered notes, links, and files into a searchable, auto-organized memory graph. The system should let a user capture information in one place, let AI classify and connect it, visualize it as an interactive graph, and answer questions from the user’s own accumulated knowledge.

The architecture is designed around five major layers:
1. Capture Layer
2. Knowledge Processing Layer
3. Relationship Layer
4. Visualization Layer
5. Question Answering Layer

---

## 2. High-Level System Overview

```mermaid
flowchart TD
    A[User captures note / link / file] --> B[Capture Service]
    B --> C[Raw Storage]
    C --> D[Classification Service]
    D --> E[Wiki Note Store]
    E --> F[Embedding + Link Service]
    F --> G[Knowledge Graph Data]
    G --> H[Graph Renderer]
    E --> I[Query / RAG Service]
    I --> J[Streamlit App]
    H --> J
```

---

## 3. Core Design Principles

- Single ingestion entry point: everything enters through one capture flow.
- Immutable raw memory: raw captures are never overwritten; they remain the source of truth.
- Derived knowledge: wiki notes, summaries, embeddings, and graph links are generated from raw content.
- Semantic linking: related ideas are discovered automatically using embeddings.
- Retrieval-first answers: questions are answered from the user’s own notes, not from generic model memory alone.
- Simple deployment: the final product should be deployable as a lightweight web app.

---

## 4. System Components

### 4.1 Capture Layer
Purpose: accept any incoming item and store it safely.

Responsibilities:
- Accept a note, URL, or file path.
- Generate a unique ID and timestamp.
- Save the raw item in the raw storage folder.
- Preserve metadata like source type, original filename, and timestamp.

Inputs:
- Plain text note
- URL
- Local file path

Outputs:
- Raw capture file with metadata
- A stable record ID for downstream processing

Suggested files:
- capture.py
- raw/

Data shape:
```json
{
  "id": "capture_20260802_001",
  "timestamp": "2026-08-02T10:30:00Z",
  "type": "note|link|file",
  "source": "user_input",
  "content": "raw content here",
  "metadata": {
    "filename": "",
    "url": "",
    "tags": []
  }
}
```

---

### 4.2 Knowledge Processing Layer
Purpose: transform raw captures into structured, useful knowledge.

Responsibilities:
- Send each raw capture to an LLM for classification.
- Assign a PARA category: Projects, Areas, Resources, Archives.
- Generate tags and a one-line summary.
- Create a wiki note entry from the raw input.

Suggested files:
- classify.py
- wiki/

Output schema:
```json
{
  "id": "note_001",
  "source_capture_id": "capture_20260802_001",
  "title": "Example note",
  "category": "Projects",
  "tags": ["python", "ai"],
  "summary": "Short summary of the note",
  "content": "Full note content",
  "created_at": "2026-08-02T10:30:00Z"
}
```

---

### 4.3 Relationship Layer
Purpose: find semantic connections between notes automatically.

Responsibilities:
- Generate embeddings for each note.
- Compare embeddings to identify similar items.
- Auto-create links between relevant notes.
- Store relationships for graph generation.

Suggested files:
- link.py
- embeddings/

Core approach:
- Use sentence-transformers or a lightweight local embedding model.
- Compare cosine similarity between note embeddings.
- If similarity exceeds a threshold, connect the notes.

Output schema:
```json
{
  "source_note_id": "note_001",
  "target_note_id": "note_002",
  "similarity": 0.83,
  "reason": "semantic similarity"
}
```

---

### 4.4 Graph Layer
Purpose: represent the knowledge base as a living, interactive map.

Responsibilities:
- Read all wiki notes and their relationships.
- Convert them into node and edge structures.
- Export graph data in JSON.
- Render the graph in the UI with zoom, drag, and hover support.

Suggested files:
- build_graph.py
- graph.json
- static/ or templates/ for graph UI

Graph schema:
```json
{
  "nodes": [
    {"id": "note_001", "label": "Project Idea", "category": "Projects"},
    {"id": "note_002", "label": "Research Note", "category": "Resources"}
  ],
  "edges": [
    {"from": "note_001", "to": "note_002", "weight": 0.83}
  ]
}
```

---

### 4.5 Query / RAG Layer
Purpose: answer user questions from the user’s personal knowledge base.

Responsibilities:
- Embed the user question.
- Retrieve the most relevant notes.
- Build a context window from those notes.
- Send the context to an LLM to synthesize a grounded answer.

Suggested files:
- ask.py

Workflow:
1. Receive a natural-language question.
2. Find top-k similar notes.
3. Use retrieved notes as the knowledge source.
4. Return an answer with citations or note references.

Output:
```json
{
  "answer": "Synthesized answer from the user’s notes",
  "sources": ["note_001", "note_002"]
}
```

---

### 4.6 Presentation Layer
Purpose: provide a usable front end for the system.

Responsibilities:
- Show the interactive graph.
- Provide a search bar for questions.
- Display answers and source references.
- Let the user explore knowledge visually and textually.

Suggested file:
- app.py

Tech choice:
- Streamlit for fast development
- Optional JavaScript graph library such as vis-network or Cytoscape.js for richer graph interactions

---

## 5. Data Architecture

### 5.1 Storage Structure
```text
secondself/
├── raw/                  # raw captures
├── wiki/                 # classified and linked notes
├── embeddings/           # serialized embeddings or vectors
├── graph.json            # graph export
├── config/               # settings and env files
├── logs/                 # debug and processing logs
├── capture.py
├── classify.py
├── link.py
├── build_graph.py
├── ask.py
├── app.py
├── requirements.txt
└── README.md
```

### 5.2 File-Based Storage Approach
- Raw captures stored as markdown/text files or JSON files.
- Wiki notes stored as markdown files with frontmatter metadata.
- Graph data exported as JSON for UI consumption.
- Embeddings stored as npy, parquet, or JSON depending on scale.

This keeps the project simple and deployable without needing a database at first.

---

## 6. End-to-End Workflow

### Week 1: Capture Pipeline
1. User enters a note, URL, or file.
2. capture.py generates an ID and timestamp.
3. The item is saved into raw/.
4. The system confirms successful capture.

### Week 2: Self-Organizing Wiki
1. classify.py reads raw captures.
2. An LLM assigns a PARA category, tags, and summary.
3. The result is written into wiki/ as structured notes.
4. link.py generates embeddings and connects related notes.

### Week 3: Living Brain
1. build_graph.py reads the wiki and links.
2. It creates node/edge JSON.
3. The UI renders an interactive graph.

### Week 4: Ask Your Brain
1. User asks a natural-language question.
2. ask.py retrieves the most relevant notes.
3. The LLM synthesizes an answer using those notes.
4. The answer is shown in the app and linked to the source notes.

---

## 7. Technical Stack

### Backend
- Python 3.10+
- requests or openai/groq SDK for LLM access
- sentence-transformers for embeddings
- numpy / scikit-learn for vector operations
- streamlit for the app UI

### Frontend
- Streamlit for MVP
- Optional vis-network / Cytoscape.js for richer graph UI

### Storage
- Local filesystem (simple and reliable)
- JSON and Markdown files for initial release

### Deployment
- Streamlit Cloud
- Hugging Face Spaces
- Optional Docker deployment later

---

## 8. Suggested Module Responsibilities

| Module | Responsibility |
|---|---|
| capture.py | Save raw input to raw/ with ID and timestamp |
| classify.py | Categorize notes using PARA and generate summary/tags |
| link.py | Create embeddings and connect related notes |
| build_graph.py | Convert wiki + links into graph.json |
| ask.py | Perform retrieval-augmented question answering |
| app.py | Combine graph view + semantic search UI |

---

## 9. Failure Handling and Edge Cases

- Missing API key for LLM -> fall back to a simple heuristic classifier.
- Empty or malformed input -> reject with a clear error.
- Duplicate captures -> avoid duplicate storage by hashing content or checking existing IDs.
- Weak similarity -> keep no link rather than forcing a relationship.
- Large note set -> batch processing and caching for embeddings.

---

## 10. Recommended Implementation Phases

### Phase 0: Setup
- Create project folders.
- Create requirements.txt.
- Set up environment variables.

### Phase 1: Capture
- Implement capture.py.
- Test on 10+ real items.

### Phase 2: Organize
- Implement classification and wiki generation.
- Run on 15+ items.

### Phase 3: Graph
- Implement graph generation and interactive visualization.

### Phase 4: Ask
- Implement retrieval + LLM answer synthesis.

### Phase 5: Deploy
- Package the app for Streamlit Cloud or Hugging Face Spaces.
- Add README and setup instructions.

---

## 11. Expected Result
By the end of implementation, the project will provide:
- one entry point for capturing knowledge,
- automatic AI-based organization,
- semantic linking between related ideas,
- a visual knowledge graph,
- natural-language question answering over the user’s own notes,
- and a public web app that demonstrates the whole system.
