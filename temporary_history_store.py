from langchain_core.chat_history import InMemoryChatMessageHistory

session_ids = {}
    
def get_history(session_id):
    if session_id not in session_ids:
        session_ids[session_id] = InMemoryChatMessageHistory()
    return session_ids[session_id]