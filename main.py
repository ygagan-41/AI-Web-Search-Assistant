from search.search_engine import search_web
from processing.processor import process_results
from core.llm import llm
from core.prompts import prompt
from utils.helpers import display_answer, display_sources
from core.query_rewriter import rewrite_query
from core.memory import(
    add_ai_message,
    add_user_message,
    get_chat_history,
    clear_memory
)


def main():

    print("========== AI WEB SEARCH ASSISTANT ==========")

    while True:
        try:
            question = input("\nAsk your question (or type 'exit'): ").strip()

            if question.lower() == "exit":
                print("Goodbye! Thanks for using AI Web Search Assistant.")
                break

            if not question:
                print("Please enter a valid question.")
                continue

            history = get_chat_history()

            history_text = "\n".join(
                f"{message.type}: {message.content}"
                for message in history
            )

            # Rewrite user question using conversation history
            rewritten_query = rewrite_query(question, history_text)
            print(f"\nSearching for: {rewritten_query}")

            # Tavily search
            response = search_web(rewritten_query)

            # Process results
            processed_data = process_results(response)

            if not processed_data:
                print("No search results found.")
                continue

            # Create context
            context = "\n\n".join(
                f"Title: {item['title']}\n"
                f"Content: {item['content']}\n"
                f"URL: {item['url']}"
                for item in processed_data
            )

            # Generate answer
            chain = prompt | llm

            result = chain.invoke({
                "question": question,
                "context": context,
                "history": history_text
            })

            add_user_message(question)
            add_ai_message(result.content)

            # Display output
            display_answer(result)
            display_sources(processed_data)

        except Exception as e:
            print(f"Something went wrong: {e}")


if __name__ == "__main__":
    main()
