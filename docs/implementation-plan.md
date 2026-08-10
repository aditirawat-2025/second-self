# SecondSelf Implementation Plan

## 1. Goal
Build a personal AI knowledge system that can:
- capture notes, links, and files in one place,
- classify them automatically using PARA,
- link related ideas using embeddings,
- visualize them as an interactive graph,
- answer questions from the user’s own knowledge base,
- and deploy the app publicly.

This plan follows the problem statement and architecture and breaks the work into clear phases.

---

## 2. Phase 0 — Project Setup

### Objective
Create the repository structure and the baseline environment for development.

### Tasks
- Create the main project folder.
- Create the following directories:
  - raw/
  - wiki/
  - embeddings/
  - logs/
  - config/
- Create starter files:
  - requirements.txt
  - README.md
  - .env.example
  - architecture.md
  - implementation-plan.md
- Set up a Python environment.
- Install core dependencies:
  - streamlit
  - sentence-transformers
  - torch
  - numpy
  - requests
  - python-dotenv

### Deliverables
- Working project skeleton
- Dependency list ready for installation
- Environment configuration template

### Success Criteria
- Project folders exist
- Python environment can install dependencies successfully
- Repo is ready for implementation

---

## 3. Phase 1 — Capture Pipeline

### Objective
Build the first milestone: one command that captures notes, links, and files into raw/ with metadata.

### Tasks
- Implement capture.py.
- Support three input types:
  - plain text note
  - URL/link
  - local file path
- Generate:
  - unique ID
  - timestamp
  - source type
  - raw saved content
- Save each capture in raw/ as a structured JSON or markdown file.
- Ensure each capture includes metadata for downstream use.
- Test on at least 10 real items collected from the user’s own notes, links, and files.

### Suggested Capture Format
```json
{
  "id": "capture_20260802_001",
  "timestamp": "2026-08-02T10:30:00Z",
  "type": "note",
  "content": "...",
  "metadata": {
    "source": "user_input"
  }
}
```

### Deliverables
- capture.py
- raw/ populated with 10+ real captures

### Success Criteria
- One command captures all supported input types
- Every item has a timestamp and unique ID
- Raw storage contains real data, not test data

---

## 4. Phase 2 — Classification and Wiki Generation

### Objective
Turn raw captures into organized knowledge entries in wiki/.

### Tasks
- Implement classify.py.
- For each raw capture, call an LLM to generate:
  - PARA category: Projects, Areas, Resources, Archives
  - tags
  - one-line summary
- Create a wiki note entry from the classified capture.
- Store the note as markdown or JSON with metadata.
- Preserve the link between source capture and generated wiki note.
- Run the pipeline across the captured dataset.

### Suggested Wiki Note Structure
```json
{
  "id": "note_001",
  "source_capture_id": "capture_20260802_001",
  "category": "Projects",
  "tags": ["python", "ai"],
  "summary": "Short summary",
  "content": "Full note content"
}
```

### Deliverables
- classify.py
- wiki/ populated with organized note files
- PARA classification applied to all captured items

### Success Criteria
- Every raw capture becomes a classified wiki note
- Category, tags, and summary are generated automatically
- The system can process 15+ real items

---

## 5. Phase 3 — Auto-Linking with Embeddings

### Objective
Make the knowledge base self-organizing by discovering related notes automatically.

### Tasks
- Implement link.py.
- Generate embeddings for each wiki note.
- Compare note embeddings using cosine similarity.
- If similarity is above a threshold, create a link between the notes.
- Save links into a structured relationship file or embed them in wiki metadata.
- Avoid over-linking by using a reasonable threshold.

### Suggested Link Logic
- Convert note content + summary into embeddings.
- Compute similarity between each pair.
- Create links when similarity is above a threshold such as 0.70–0.80.

### Deliverables
- link.py
- relationship data for connected notes
- wiki notes with auto-generated links

### Success Criteria
- Embeddings are generated for notes
- Similar notes are linked without manual tagging
- Related content is discoverable by the system

---

## 6. Phase 4 — Graph Construction

### Objective
Convert the wiki and relationships into a visual knowledge graph.

### Tasks
- Implement build_graph.py.
- Read wiki notes and their links.
- Build node and edge lists.
- Export graph data as JSON.
- Create a basic graph visualization page or UI component.
- Ensure the graph is built from real notes rather than dummy data.

### Suggested Graph Data
```json
{
  "nodes": [
    {"id": "note_001", "label": "My Note", "category": "Projects"}
  ],
  "edges": [
    {"from": "note_001", "to": "note_002", "weight": 0.82}
  ]
}
```

### Deliverables
- build_graph.py
- graph.json
- interactive graph view in the app

### Success Criteria
- Nodes and edges are generated from real wiki content
- Graph JSON is valid and consumable by the UI
- Basic visualization works locally

---

## 7. Phase 5 — Question Answering with RAG

### Objective
Allow the user to ask questions in plain English and receive answers grounded in their own notes.

### Tasks
- Implement ask.py.
- Build a retrieval step:
  - embed the question,
  - find relevant notes,
  - retrieve the top-k matches.
- Build a prompt using the retrieved notes as context.
- Send the prompt to an LLM to synthesize an answer.
- Return the answer along with source note references.
- Test on real questions about the user’s own content.

### Suggested Flow
1. User asks a question.
2. The system finds related notes.
3. The LLM answers based on those notes.
4. The answer is returned with source links.

### Deliverables
- ask.py
- working retrieval-based Q&A flow

### Success Criteria
- Answers are based on the user’s own stored knowledge
- The system can answer questions about captured notes
- Source references are included

---

## 8. Phase 6 — Streamlit Application Integration

### Objective
Combine the full experience into one app.

### Tasks
- Implement app.py.
- Add two main views:
  - interactive graph view
  - question-answering interface
- Connect the app to:
  - captured data,
  - wiki notes,
  - graph data,
  - ask() function.
- Provide a simple but polished UI.
- Allow the user to explore the brain and ask questions in one place.

### Deliverables
- One unified Streamlit app
- Graph + search interface in the same app

### Success Criteria
- The app loads successfully
- The graph renders from actual project data
- The question-answering interface works locally

---

## 9. Phase 7 — Local Testing and Debugging

### Objective
Verify the system works end to end on real user data.

### Tasks
- Run the full flow locally:
  1. capture a note/link/file
  2. classify it
  3. link it to related notes
  4. build the graph
  5. ask a question about it
- Check for issues with:
  - missing files
  - duplicate captures
  - weak similarity links
  - LLM availability
  - graph rendering failures
- Improve error messages and fallback behavior.

### Deliverables
- Verified local workflow
- Debugged and stabilized build

### Success Criteria
- End-to-end workflow works without manual fixes
- The system can be demonstrated locally

---

## 10. Phase 8 — Deployment Preparation

### Objective
Prepare the project for public deployment.

### Tasks
- Add proper README instructions.
- Ensure requirements.txt is complete.
- Add a .env.example file for API keys.
- Check for environment issues on deployment platforms.
- Prepare the app for Streamlit Cloud or Hugging Face Spaces.
- Set up a public GitHub repository.

### Deliverables
- Deployment-ready repository
- Setup instructions for users

### Success Criteria
- Repository is clean and documented
- The app can be deployed with minimal setup

---

## 11. Phase 9 — Public Deployment and Final Validation

### Objective
Publish the system and verify it works live.

### Tasks
- Deploy the app to Streamlit Cloud or Hugging Face Spaces.
- Test the public URL.
- Validate the full workflow in the deployed environment.
- Fix deployment issues if any appear.
- Capture screenshots and final notes for presentation.

### Deliverables
- Public URL
- Deployed version of SecondSelf
- Final working demo

### Success Criteria
- The public app is live
- Graph loading and Q&A both work
- End-to-end flow is demonstrated successfully

---

## 12. Recommended Execution Order

1. Setup environment and folders
2. Build capture pipeline
3. Implement classification and wiki generation
4. Add embeddings and auto-linking
5. Create graph export and visualization
6. Implement question answering
7. Integrate all components into Streamlit
8. Test locally
9. Deploy publicly
10. Polish documentation and final presentation

---

## 13. Risk Areas and Mitigations

### Risk: LLM API availability
Mitigation:
- Make the app support a fallback classifier when no API key is available.

### Risk: Poor similarity results
Mitigation:
- Tune the similarity threshold and use summary-based embeddings.

### Risk: Graph becomes cluttered
Mitigation:
- Limit visible links and use node size or category-based styling.

### Risk: Deployment environment issues
Mitigation:
- Keep the app lightweight and use simple dependencies.

---

## 14. Final Outcome
By the end of this implementation plan, the project will have:
- a working capture system,
- AI-based classification and discovery,
- a living knowledge graph,
- natural-language question answering over personal notes,
- and a public deployment of SecondSelf.
