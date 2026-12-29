######################################################
######################################################
# Run this code only once or it will create dublicates
######################################################
######################################################
from langchain_core.documents import Document
from pathlib import Path 
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

root = Path(r'C:\Users\Krish\Downloads\Project-X\Data_Raw\PythonDocs')
docs  = []

for p in root.rglob("*"):
    
    if p.suffix not in {'.txt', '.pdf', '.rst'} : 
        continue
    
    rel = p.relative_to(root)
    docs.append(Document(
        page_content= p.read_text(encoding = 'utf-8'),
        metadata = {
            'category' : rel.parts[0] if len(rel.parts) > 1 else "general",
            "source" : rel.as_posix(),
        },
    ))
    
splitter = RecursiveCharacterTextSplitter.from_language(Language.RST, chunk_size = 1200, chunk_overlap = 120)
    
chunks = splitter.split_documents(docs)

store = Chroma(embedding_function = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"),
    persist_directory = 'chroma_docs'
)