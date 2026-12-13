from langchain_ollama.chat_models import ChatOllama
from langchain_ollama.embeddings import OllamaEmbeddings

from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import DirectoryLoader

def ai_model(message):
    print(message)