# AmbedkarGPT - Intern Task

This project is a Retrieval-Augmented Generation (RAG) based AI chatbot that answers questions based on an excerpt from Dr. B.R. Ambedkar's speech on the caste system and the sanctity of the shastras. It uses LangChain for text processing, ChromaDB for vector storage, HuggingFace embeddings for semantic search, and Ollama's Mistral model for generating responses.

## Project Structure

- `main.py`: The main script that loads the text, processes it, stores embeddings in ChromaDB, and runs an interactive query loop.
- `speech.txt`: The source text file containing an excerpt from Ambedkar's speech.
- `requirements.txt`: List of Python dependencies.
- `chroma_store/`: Directory where ChromaDB stores the vector database (auto-generated).
- `.gitignore`: Git ignore file for Python projects with additions for ML/AI caches.
- `venv/`: Virtual environment directory (not committed to repo).

## Features

- **Text Loading and Chunking**: Loads `speech.txt` and splits it into manageable chunks using RecursiveCharacterTextSplitter.
- **Embeddings**: Uses HuggingFace's `sentence-transformers/all-MiniLM-L6-v2` model to generate embeddings.
- **Vector Database**: Stores embeddings in ChromaDB for efficient similarity search.
- **LLM Integration**: Uses Ollama's Mistral model to generate answers based on retrieved context.
- **Interactive Querying**: Runs a loop where users can input questions, and the bot responds using only the provided context.

## Prerequisites

Before running the project, ensure you have the following installed:

1. **Python 3.8+**: Download from [python.org](https://www.python.org/downloads/).
2. **Ollama**: Install Ollama from [ollama.ai](https://ollama.ai/). After installation, pull the Mistral model:
   ```
   ollama pull mistral
   ```
   Ensure Ollama is running in the background.

## Installation

1. **Clone the Repository**:
   ```
   git clone https://github.com/Nachiket858/AmbedkarGPT-Intern-Task.git
   cd AmbedkarGPT-Intern-Task
   ```

2. **Set Up Virtual Environment** (Recommended):
   ```
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```
   pip install -r requirements.txt
   ```

   Note: The `requirements.txt` was generated using `pip freeze`, so it includes all dependencies. If you encounter issues, you can manually install the core packages:
   ```
   pip install langchain langchain-chroma langchain-community langchain-text-splitters langchain-ollama chromadb sentence-transformers
   ```

## Running the Project

1. **Ensure Ollama is Running**:
   Start Ollama if it's not already running:
   ```
   ollama serve
   ```

2. **Run the Script**:
   ```
   python main.py
   ```

3. **Interact with the Chatbot**:
   - The script will process `speech.txt`, create embeddings, and store them in `chroma_store/`.
   - Once ready, it will prompt: "Enter your query:"
   - Type your question about the speech (e.g., "What is the problem with caste according to Ambedkar?").
   - The bot will retrieve relevant text chunks and generate an answer using Mistral.
   - Type 'exit' to quit.

## How It Works

1. **Data Loading**: `speech.txt` is loaded using LangChain's `TextLoader`.
2. **Text Splitting**: The text is split into chunks of 100 characters with 20-character overlap for better context retention.
3. **Embedding Generation**: Each chunk is converted to a vector using HuggingFace embeddings.
4. **Storage**: Vectors are stored in ChromaDB under the collection "my_collection".
5. **Query Processing**:
   - User input is embedded and used to search for the top 4 similar chunks.
   - A prompt is constructed with the context and query.
   - Mistral generates a response, instructed to use only the context or say the document doesn't provide the information.
6. **Loop**: Continues until 'exit' is entered.

## Example Interaction

```
============ Ready for querying ============
Type 'exit' to quit

Enter your query: What does Ambedkar say about the shastras?
Assistant: Ambedkar argues that the real remedy for caste is to destroy the belief in the sanctity of the shastras. He states that the problem of caste is not just social reform but overthrowing the authority of the shastras. As long as people believe in their sanctity, caste cannot be eradicated.

Enter your query: exit
```

## Notes

- The first run may take time to download the embedding model and process the text.
- ChromaDB persists data in `chroma_store/`, so subsequent runs will reuse the stored embeddings.
- If you modify `speech.txt`, delete `chroma_store/` to reprocess.
- The bot is designed to answer only based on the provided text; it will not use external knowledge.

## Troubleshooting

- **Ollama Issues**: Ensure Ollama is installed and the Mistral model is pulled. Check with `ollama list`.
- **Dependency Errors**: Try updating pip and reinstalling: `pip install --upgrade pip` then `pip install -r requirements.txt`.
- **Embedding Model Download**: First run may download ~90MB; ensure internet connection.
- **Port Conflicts**: If Ollama runs on a custom port, adjust in code if needed (default is fine).

## License

This project is for educational purposes. The text in `speech.txt` is an excerpt from Dr. B.R. Ambedkar's works, used under fair use for demonstration.

## Contributing

Feel free to fork and contribute improvements, such as adding more text sources or enhancing the UI.
