from langchain_core.prompts import ChatPromptTemplate
from core.llm import llm

rewrite_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a search query rewriting assistant.

        Your job is to convert the user's question into
        a clear, standalone web search query.

        Use the conversation history to understand
        references and incomplete questions.

        Rules:
        - Resolve pronouns using conversation history.
        - Preserve the original meaning.
        - Do not answer the question.
        - Return only the rewritten search query.
        - If the question is already standalone,
          keep its meaning unchanged.
        """
    ),
    (
        "human",
        """
        Conversation History:
        {history}

        Current Question:
        {question}
        """
    )
])

def rewrite_query(question, history):

    chain = rewrite_prompt | llm 

    response = chain.invoke({
        "question":question,
        "history":history
    })
    return response.content.strip()