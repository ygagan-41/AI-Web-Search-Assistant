import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

import streamlit as st
from search.search_engine import search_web
from processing.processor import process_results
from core.llm import llm
from core.prompts import prompt
from core.query_rewriter import rewrite_query


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Web Research Assistant",
    page_icon="🔎",
    layout="wide"
)


# ---------------- SESSION MEMORY ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🔎 Research AI")

    st.caption("Your conversational web research assistant")

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("### Features")
    st.markdown("""
    - 🌐 Live web search
    - 📚 Source references
    """)

    st.divider()

    st.caption("Powered by Tavily + Groq + LangChain")


# ---------------- MAIN HEADER ----------------

st.title("AI Web Research Assistant")

st.markdown(
    "Ask anything. Research the web. Get intelligent answers."
)

st.divider()


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            if message.get("query"):
                st.caption(
                    f"🔎 Search query: {message['query']}"
                )

            if message.get("sources"):

                with st.expander("📚 View Sources"):

                    for index, source in enumerate(
                        message["sources"], start=1
                    ):
                        st.markdown(
                            f"{index}. [{source['title']}]"
                            f"({source['url']})"
                        )


# ---------------- USER INPUT ----------------

question = st.chat_input("Ask your research question...")


if question:

    # Get previous conversation before adding current question
    history_text = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in st.session_state.messages
    )

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    try:

        with st.chat_message("assistant"):

            with st.spinner("Understanding your question..."):

                # Rewrite query
                rewritten_query = rewrite_query(
                    question,
                    history_text
                )

            st.caption(f"🔎 Searching: {rewritten_query}")

            with st.spinner("Searching the web..."):

                # Tavily search
                response = search_web(rewritten_query)

                # Process results
                processed_data = process_results(response)

            if not processed_data:

                answer = "I couldn't find relevant search results."

                st.warning(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "query": rewritten_query,
                    "sources": []
                })

            else:

                # Create context
                context = "\n\n".join(
                    f"Title: {item['title']}\n"
                    f"Content: {item['content']}\n"
                    f"URL: {item['url']}"
                    for item in processed_data
                )

                with st.spinner("Generating your answer..."):

                    # Generate answer
                    chain = prompt | llm

                    result = chain.invoke({
                        "question": question,
                        "context": context,
                        "history": history_text
                    })

                    answer = result.content

                st.markdown(answer)

                with st.expander("📚 View Sources"):

                    for index, source in enumerate(
                        processed_data, start=1
                    ):
                        st.markdown(
                            f"{index}. [{source['title']}]"
                            f"({source['url']})"
                        )

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "query": rewritten_query,
                    "sources": processed_data
                })

    except Exception as e:

        st.error(f"Something went wrong: {e}")
