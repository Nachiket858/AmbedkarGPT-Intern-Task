from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_ollama.llms import OllamaLLM

# Load text file
loader = TextLoader("speech.txt")
data = loader.load()

# Split into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = text_splitter.split_text(data[0].page_content)

# Embeddings model
embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Chroma DB
db = Chroma(
    collection_name="my_collection",
    embedding_function=embedding_model,
    persist_directory="chroma_store"
)

db.add_texts(texts=chunks)

# Load Ollama model
llm = OllamaLLM(model="mistral")

print("============ Ready for querying ============")
print("Type 'exit' to quit")

while True:
    query = input("Enter your query: ")

    if query.lower() == 'exit':
        break

    # Retrieve top 4 chunks
    context = db.similarity_search(query, k=4)

    # OPTIONAL
    # # Extract only the text content
    # context = "\n\n".join([d.page_content for d in docs])
    
    # Build prompt
    prompt = f"""
You are an AI assistant. Use ONLY the context below to answer the question.
If the context does not contain the answer, say "The document does not provide that information."

Context:
{context}

Question: {query}

Answer:
"""

    # Generate answer
    model_response = llm.invoke(prompt)
    print("\nAssistant:", model_response)
