# 📚 Manuel: Simple RAG

A learning repository dedicated to building and understanding a Retrieval-Augmented Generation (RAG) system from the ground up. The goal is to demystify the core components of RAG and create a functional, local setup.

---

## 🎯 Project Goals

This project is focused purely on **learning and simplicity**. Our goals are incremental, moving from a basic implementation to a slightly more robust one.

### Phase 1: The Core Foundation (Simple RAG)

* ✅ **Understand the Pipeline:** Clearly define and implement the two stages: **Retrieval** and **Generation**.
* ✅ **Document Ingestion:** Successfully load, chunk, and embed a local document (e.g., a simple `.txt` or `.pdf` file).
* ✅ **Vector Database Setup:** Implement a local vector store (like **ChromaDB** or **FAISS**) to efficiently store and query embeddings.
* ✅ **Basic Retrieval:** Execute a similarity search to retrieve the top $k$ most relevant chunks for a given user query.
* ✅ **Contextual Generation:** Use the retrieved chunks to construct an LLM prompt and generate a context-grounded answer.

### Phase 2: Enhancing Retrieval

* ⏳ **Test Different Chunking Strategies:** Experiment with various chunk sizes and overlaps to see how they impact retrieval quality.
* ⏳ **Explore Different Embedding Models:** Compare the results of a simple open-source embedding model with a commercial one (if applicable).
* ⏳ **Metadata Filtering:** Introduce basic metadata (e.g., source file name) and learn how to filter retrieval results based on this data.

### Phase 3: Improving Generation

* ⏳ **Prompt Engineering:** Refine the system prompt to encourage better citation and more faithful adherence to the provided context.
* ⏳ **Evaluation:** Implement a basic method (even manual) to evaluate if the generated answers are **grounded** in the retrieved context.

## 💻 Getting Started

1.  **Clone the repository:**
    ```bash
    git clone [your-repo-link]
    cd simple-rag-manuel
    ```
2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate # On Windows use `venv\Scripts\activate`
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt 
    # (Note: Need to create this file based on chosen stack)
    ```
4.  **Run the core script:**
    ```bash
    python simple_rag.py
    ```

---

## 📝 Learning Log

| Date | Achievement | Notes |
| :--- | :--- | :--- |
| Dec 3, 2025 | Initial setup and dependency installation. | Decided on **LangChain** and **ChromaDB** for the first iteration. |
| [Date] | [Achievement] | [Notes] |