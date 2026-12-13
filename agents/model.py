from langchain_ollama.chat_models import ChatOllama
from langchain_ollama.embeddings import OllamaEmbeddings

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import DirectoryLoader

def ai_model(message):
    print(message)

    template = PromptTemplate(
        template= 'Analyze the given text and answer as per the request\n {text}',
        input_variables= ['text']
    )
    
    model = 