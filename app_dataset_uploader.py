from datasets import load_dataset

from knowledge_base import KnowledgeBaseService

ds = load_dataset("wikimedia/wikipedia", "20231101.zh-classical")['train']
service = KnowledgeBaseService()

for data in ds:
    service.upload_by_str(data['text'], data['title'])
