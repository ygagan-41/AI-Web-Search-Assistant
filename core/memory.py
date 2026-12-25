from langchain_core.chat_history import InMemoryChatMessageHistory

chat_history = InMemoryChatMessageHistory()


def add_user_message(message):
    chat_history.add_user_message(message)


def add_ai_message(message):
    chat_history.add_ai_message(message)


def get_chat_history():
    return chat_history.messages


def clear_memory():
    chat_history.clear()