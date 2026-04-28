import os
import json

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import messages_to_dict, messages_from_dict

import config

class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self, session_id: str, storage_path: str) -> None:
        self.session_id = session_id
        self.storage_path = storage_path

        self.file_path = os.path.join(self.storage_path, self.session_id)

    def add_messages(self, messages: list):
        updated_messages = list(self.messages) + messages

        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(messages_to_dict(updated_messages), f)
        
    @property
    def messages(self):
        try:
            with open(self.file_path, 'r') as f:
                messages = json.load(f)
            return messages_from_dict(messages)
        except FileNotFoundError:
            return []
        
    def clear(self):
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump([], f)

def get_history(session_id):
    return FileChatMessageHistory(session_id, config.file_history_path)
