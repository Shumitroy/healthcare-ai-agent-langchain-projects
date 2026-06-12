from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def load_knowledge_base(file_path: str = "data/patient_faq.md"):
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()
    return documents
def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=150,
        chunk_overlap=20
    )

    chunks = text_splitter.split_documents(documents)

    return chunks

def create_vector_store(chunks):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vector_store = FAISS.from_documents(chunks, embeddings)
    return vector_store

def retrieve_context(query, vector_store, k=1):
    results = vector_store.similarity_search_with_score(query, k=k)
    return results

if __name__ == "__main__":

    docs = load_knowledge_base()

    chunks = split_documents(docs)

    vector_store = create_vector_store(chunks)

    query = "Can I stop taking my medication if I feel better?"

    results = retrieve_context(query, vector_store)

    print(f"Retrieved chunks: {len(results)}")
    print("-"*50)

    for i, doc in enumerate(results):
        print(f"Chunk {i+1}")
        print(doc.page_content)
        print("-"*50)