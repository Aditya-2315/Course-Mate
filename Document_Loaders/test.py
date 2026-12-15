from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader

splitter  = CharacterTextSplitter(
    chunk_size = 50,
    chunk_overlap = 1,
)

data = TextLoader("Document Loaders/notes.txt")

docs = data.load()

chunks = splitter.split_documents(docs)

for i in chunks:
    print(i.page_content)
    print()
    print()