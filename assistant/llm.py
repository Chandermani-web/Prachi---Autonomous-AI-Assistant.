from django.conf import settings
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI

def conversation_model():
    if settings.OPENROUTER_API_KEY:
        return ChatOpenAI(model=settings.OPENROUTER_CHAT_MODEL,api_key=settings.OPENROUTER_API_KEY,base_url="https://openrouter.ai/api/v1",temperature=0.4,max_retries=2)
    if settings.GROQ_API_KEY: return ChatGroq(model=settings.GROQ_MODEL,api_key=settings.GROQ_API_KEY,temperature=0.3,max_retries=2)
    raise RuntimeError("Configure OPENROUTER_API_KEY or GROQ_API_KEY in .env")
def fallback_model():
    if not settings.GROQ_API_KEY: return None
    return ChatGroq(model=settings.GROQ_MODEL,api_key=settings.GROQ_API_KEY,temperature=0.3,max_retries=2)
def summarization_model():
    if settings.MISTRAL_API_KEY: return ChatMistralAI(model=settings.MISTRAL_MODEL,api_key=settings.MISTRAL_API_KEY,temperature=0.3,max_retries=2)
    return conversation_model()
def embedder():
    from langchain_huggingface import HuggingFaceEndpointEmbeddings
    if not settings.HUGGINGFACE_API_KEY: raise RuntimeError("Configure HUGGINGFACE_API_KEY first")
    return HuggingFaceEndpointEmbeddings(model=settings.HUGGINGFACE_EMBEDDING_MODEL,huggingfacehub_api_token=settings.HUGGINGFACE_API_KEY)
