from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import MarkdownHeaderTextSplitter

def load_knowledge_base(file_path: str = "data/patient_faq.md"):
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()
    return documents
def split_documents(documents):
    markdown_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("##", "section"),
            ("###", "question"),
        ]
    )

    chunks = markdown_splitter.split_text(documents[0].page_content)

    return chunks

def get_embeddings():
    # One shared place for the model name. The index must be searched with
    # the same embedding model that built it.
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

def create_vector_store(chunks):
    vector_store = FAISS.from_documents(chunks, get_embeddings())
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