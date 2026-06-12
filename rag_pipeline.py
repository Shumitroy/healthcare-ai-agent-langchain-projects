from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_knowledge_base(file_path: str = "data/patient_faq.md"):
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()
    return documents
def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    chunks = text_splitter.split_documents(documents)

    return chunks

if __name__ == "__main__":
    docs = load_knowledge_base()

    chunks = split_documents(docs)

    print(f"Number of chunks: {len(chunks)}")
    print("-" * 50)
    print(chunks[0].page_content)