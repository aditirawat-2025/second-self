# SecondSelf Edge Cases and Corner Scenarios

## 1. Purpose
This document records the important edge cases, corner scenarios, and failure modes that could affect the SecondSelf project during development, testing, or deployment.

The goal is to make the system more robust by planning for unusual inputs, missing data, API issues, and runtime errors early.

---

## 2. Capture Layer Edge Cases

### 2.1 Empty input
- Scenario: the user provides an empty note, empty URL, or no file content.
- Expected behavior: reject the capture with a clear validation error.

### 2.2 Unsupported file type
- Scenario: the user tries to capture a file type that cannot be read or processed.
- Expected behavior: save a metadata record with an unsupported-type warning instead of crashing.

### 2.3 Large file input
- Scenario: the user captures a very large file.
- Expected behavior: truncate or summarize content safely, while preserving metadata and a warning.

### 2.4 Duplicate content
- Scenario: the same note or file is captured multiple times.
- Expected behavior: detect duplicates and avoid creating redundant entries.

### 2.5 Malformed URL
- Scenario: the user submits an invalid or broken link.
- Expected behavior: store the raw URL and mark it as invalid or unresolvable.

### 2.6 Network failure while reading a file or URL
- Scenario: the system cannot access the remote resource or local file.
- Expected behavior: save the metadata and record the error without blocking the app.

### 2.7 Special characters and encoding issues
- Scenario: content contains unusual characters, emojis, or non-UTF-8 text.
- Expected behavior: preserve content safely using UTF-8 encoding and robust parsing.

---

## 3. Classification and Wiki Generation Edge Cases

### 3.1 LLM API unavailable
- Scenario: the model service is down or credentials are missing.
- Expected behavior: fall back to a simple heuristic classifier instead of failing entirely.

### 3.2 Empty content after capture
- Scenario: the content extracted from a URL or file is empty.
- Expected behavior: generate a placeholder summary and flag the note as low-information.

### 3.3 Unexpected LLM response format
- Scenario: the LLM returns malformed JSON or an incomplete classification.
- Expected behavior: validate the response and use defaults for missing fields.

### 3.4 Category mismatch
- Scenario: the LLM assigns a category outside PARA.
- Expected behavior: normalize the category into one of the allowed PARA values.

### 3.5 Too many tags
- Scenario: the model returns an excessive number of tags.
- Expected behavior: cap the number of tags and keep the most relevant ones.

### 3.6 Very short notes
- Scenario: a note is too short to classify meaningfully.
- Expected behavior: use simple heuristics and preserve the raw content.

---

## 4. Embedding and Linking Edge Cases

### 4.1 No embeddings available
- Scenario: the embedding model fails to load or generate vectors.
- Expected behavior: skip linking for that note and log the issue.

### 4.2 Similarity threshold too strict or too loose
- Scenario: the threshold creates too few or too many links.
- Expected behavior: allow threshold tuning and provide a configurable value.

### 4.3 Very similar notes
- Scenario: multiple notes are nearly identical.
- Expected behavior: avoid creating duplicate links or merge duplicate concepts where appropriate.

### 4.4 One-note knowledge base
- Scenario: the system has only one or two notes.
- Expected behavior: gracefully render the graph without forcing unnecessary links.

### 4.5 Poor-quality content
- Scenario: notes are short or vague, causing weak embeddings.
- Expected behavior: use summary text or metadata to improve embedding quality.

### 4.6 Linking loop or self-link
- Scenario: a note links to itself or forms a loop in relationships.
- Expected behavior: prevent self-links and remove cyclic duplicates.

---

## 5. Graph Rendering Edge Cases

### 5.1 Empty graph
- Scenario: there are no notes or no links to render.
- Expected behavior: show a friendly empty-state message.

### 5.2 Graph overload
- Scenario: too many nodes make the visualization cluttered.
- Expected behavior: limit visible nodes, group by category, or allow filtering.

### 5.3 Invalid node or edge data
- Scenario: graph JSON contains missing IDs or broken references.
- Expected behavior: validate the graph data before rendering.

### 5.4 Large labels or long content
- Scenario: a note title or summary is very long.
- Expected behavior: truncate display text and preserve full content in hover or detail views.

### 5.5 Browser rendering issues
- Scenario: the graph fails to render in some environments.
- Expected behavior: provide a fallback plain list view of notes.

---

## 6. Query and RAG Edge Cases

### 6.1 Vague or ambiguous questions
- Scenario: the user asks a broad question like “what’s important?”
- Expected behavior: return a concise answer explaining that the query is broad and ask for more specificity.

### 6.2 No relevant notes found
- Scenario: the retrieval step finds no matching notes.
- Expected behavior: return a helpful response stating that no related notes were found.

### 6.3 LLM answer quality is weak
- Scenario: the answer is generic or unsupported by the notes.
- Expected behavior: include the top retrieved notes as evidence and mark the answer as grounded.

### 6.4 Too much context
- Scenario: retrieved notes exceed the model’s context limit.
- Expected behavior: truncate or rank the most relevant context before prompting.

### 6.5 Question contains typos or informal phrasing
- Scenario: the user asks in shorthand or with spelling mistakes.
- Expected behavior: still attempt retrieval using normalized text.

### 6.6 Multi-part question
- Scenario: the question asks for several things at once.
- Expected behavior: split it into sub-questions or answer the most relevant part first.

---

## 7. Data Storage and File System Edge Cases

### 7.1 Missing directories
- Scenario: raw/, wiki/, or embeddings/ does not exist.
- Expected behavior: create the directories automatically.

### 7.2 Permission issues
- Scenario: the app cannot write to disk due to permissions.
- Expected behavior: surface a clear file-system error and stop gracefully.

### 7.3 Corrupt files
- Scenario: a stored note or metadata file is malformed.
- Expected behavior: skip the bad file and log the issue.

### 7.4 Partial writes
- Scenario: a file is written partially due to interruption.
- Expected behavior: write atomically or recover from a temporary file.

### 7.5 File name collisions
- Scenario: two captures produce the same generated file name.
- Expected behavior: include a unique suffix or timestamp in the filename.

---

## 8. Deployment Edge Cases

### 8.1 Missing environment variables
- Scenario: API keys or config values are not set.
- Expected behavior: show a clear setup message and use fallback behavior where possible.

### 8.2 Streamlit or hosting platform restrictions
- Scenario: the deployment platform blocks local file writes or long-running operations.
- Expected behavior: use lightweight operations and avoid unsupported dependencies.

### 8.3 Cold start issues
- Scenario: the app takes too long to initialize after being idle.
- Expected behavior: keep startup lightweight and cache what is safe to cache.

### 8.4 Memory limitations
- Scenario: the deployed app runs out of memory while embedding many notes.
- Expected behavior: process notes in batches and limit embedding size.

---

## 9. UX and Interaction Edge Cases

### 9.1 User expects instant results
- Scenario: the user wants the app to respond quickly.
- Expected behavior: show loading states and keep the UI responsive.

### 9.2 User asks the same question repeatedly
- Scenario: repeated queries create unnecessary repeated processing.
- Expected behavior: optionally cache recent answers.

### 9.3 App is opened before data exists
- Scenario: the graph or wiki is empty when the app loads.
- Expected behavior: show onboarding guidance and placeholders.

### 9.4 Long-running processing
- Scenario: classification or embedding generation takes a long time.
- Expected behavior: show progress indicators and avoid blocking the interface.

---

## 10. Suggested Handling Strategy

To keep the system robust, the implementation should follow these principles:
- validate all inputs before processing,
- use fallback logic when AI services fail,
- log all failures instead of silently ignoring them,
- keep the app responsive with loading states,
- and make the system degrade gracefully rather than crash.

---

## 11. Priority Recommendations

### High priority
- empty input handling
- missing API keys
- duplicate capture detection
- malformed LLM responses
- missing directories and file write failures

### Medium priority
- large file handling
- graph overload
- ambiguous questions
- weak similarity handling

### Low priority
- advanced UI edge cases
- extra caching and optimization

---

## 12. Final Note
Planning for these corner cases early will make SecondSelf more reliable, easier to test, and far more resilient during both local development and public deployment.
