######################################################
######################################################
# Run this code only once or it will create dublicates
######################################################
######################################################
from langchain_core.documents import Document
from pathlib import Path 
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

root = Path(r'C:\Users\Krish\Downloads\Project-X\Data_Raw\PythonDocs')
docs  = []

for p in root.rglob("*"):
    
    if p.suffix not in {'.txt', '.pdf', '.rst'} : 
        continue
    
    rel = p.relative_to(root)
    docs.append(Document(
        page_content= p.read_text(encoding = 'utf-8'),
        
    ))
    