from langchain_community.document_loaders import TextLoader


def load_knowledge_base(file_path: str = "data/patient_faq.md"):
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()
    return documents


if __name__ == "__main__":
    docs = load_knowledge_base()

    print(f"Loaded documents: {len(docs)}")
    print(docs[0].page_content[:500])