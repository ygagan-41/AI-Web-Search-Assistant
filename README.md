# AI Web Research Assistant

An AI-powered web research assistant that searches the web, processes search results, and uses a large language model to generate clear answers with source links.

**Live Demo:** [AI Web Research Assistant](https://ai-web-search-assistant.onrender.com)

## Application Preview

![AI Web Research Assistant screenshot](assets/app-screenshot.webp)

## Features

- **Live web search:** Uses Tavily to retrieve relevant web search results.
- **AI-generated answers:** Uses Groq-hosted LLMs through LangChain to answer questions using retrieved search content.
- **Source references:** Displays links to the pages used to prepare an answer.
- **Follow-up questions:** Rewrites questions using the current conversation history so that follow-ups and references are easier to understand.
- **Streamlit interface:** Provides a chat-style interface for asking research questions.
- **New chat:** Allows users to clear the current chat displayed in the interface.

## Tech Stack

- **Python 3.13**
- **Streamlit** — user interface
- **Tavily** — web search
- **Groq** — LLM inference
- **LangChain** — prompt construction and LLM chaining
- **python-dotenv** — local environment variable loading

## How It Works

1. The user enters a research question in the Streamlit chat interface.
2. The query rewriter uses the current conversation history and the LLM to create a clear, standalone search query.
3. Tavily searches the web using the rewritten query.
4. The result processor extracts each result's title, URL, and content.
5. The application combines the processed results into context and passes that context, the original question, and conversation history to the LLM.
6. The LLM generates an answer based on the supplied search results.
7. The application displays the answer and source links.

## Project Structure

```text
AI-Web-Search-Assistant/
├── app/
│   └── ui.py
├── config/
│   └── settings.py
├── core/
│   ├── llm.py
│   ├── prompts.py
│   ├── query_rewriter.py
│   └── memory.py
├── processing/
│   └── processor.py
├── search/
│   └── search_engine.py
├── utils/
│   └── helpers.py
├── main.py
├── requirements.txt
├── pyproject.toml
├── uv.lock
└── .gitignore
```

