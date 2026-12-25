import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

try:
    TAVILY_API_KEY = st.secrets["TAVILY_API_KEY"]
except (KeyError, FileNotFoundError):
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing!")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is missing!")