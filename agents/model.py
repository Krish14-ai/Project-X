from langchain.chat_models import init_chat_model
from langchain_ollama.embeddings import OllamaEmbeddings
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import DirectoryLoader
from dotenv import load_dotenv

load_dotenv()

def ai_model(message):
    
    prompt = PromptTemplate(
        template= 'answer as per the request\n {text}',
        input_variables= ['text']
    )
    
    model = init_chat_model(
        model = 'gemini-3-flash-preview',
        model_provider="google_genai",
        temperature = 1.5
    )
    
    parser = StrOutputParser()
    
    chain = prompt | model | parser 
    
    result = chain.invoke({'text' : message})
    
    return result