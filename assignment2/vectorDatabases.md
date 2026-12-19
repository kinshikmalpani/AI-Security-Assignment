# Vector Databases

A traditional database is good at answering specific queries such as "Find the order with ID 4821" or "Find customers in Bangalore." However, it may struggle with queries like "Find documents about refund problems" because relevant documents might use terms such as "money back" or "reimbursement" instead of "refund."

A vector database addresses this problem by searching based on meaning rather than just exact keywords.

1. **Embedding:** An embedding model converts text, images or audio into numerical representations called vectors. Data with similar meanings generally has similar vectors.

2. **Storage:** The database stores these vectors along with the original data or its reference and metadata such as author, date or department.

3. **Search:** When a user submits a query, it is also converted into a vector using the same embedding model. The database retrieves the most similar vectors using measures such as cosine similarity or Euclidean distance.

As the amount of data increases, comparing every stored vector becomes inefficient. To overcome this, vector databases use **Approximate Nearest Neighbour (ANN)** indexing techniques such as HNSW, which make searches faster while allowing a small trade-off in retrieval accuracy.

Vector databases also support features such as **metadata filtering**, which narrows down search results based on specific conditions, and **hybrid search**, which combines semantic similarity with traditional keyword search.

These capabilities make vector databases particularly useful in recommendation systems, semantic search and LLM-based applications that use Retrieval-Augmented Generation (RAG).

# Hypothetical Problem: Internal Organizational Knowledge Chatbot
The objective is to develop an LLM-based chatbot that answers employee queries using company policies, technical documentation and internal reports.

The documents are divided into smaller chunks, converted into vector embeddings and stored in a vector database. When an employee submits a query, the system performs a similarity search to retrieve relevant information from the stored documents. This information is then provided to the LLM as additional context to generate accurate and relevant responses.

This approach allows the chatbot to access updated organizational information without requiring the LLM to be retrained whenever the documents change.
