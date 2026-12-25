from langchain_groq import ChatGroq
from config.settings import GROQ_API_KEY

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.5,
    api_key=GROQ_API_KEY
)