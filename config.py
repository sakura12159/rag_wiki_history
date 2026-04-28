import os

from langchain_ollama import OllamaEmbeddings, ChatOllama

# embedding model
embedding_model = OllamaEmbeddings
embedding_model_kwargs = {
    'model': 'qwen3-embedding:0.6b',
}

# chat model
chat_model = ChatOllama
chat_model_kwargs = {
    'model': 'qwen3.5:9b',
    'reasoning': False,
}

# md5
md5_path = './rag_example/md5.txt'
if not os.path.exists(md5_path):
    open(md5_path, 'w', encoding='utf-8').close()

# Chroma db
collection_name = 'rag_example'
persist_directory = './rag_example/chroma_db'
os.makedirs(persist_directory, exist_ok=True)

# RecursiveCharacterTextSplitter
chunk_size = 500  # 切分大小
chunk_overlap = 50  # 重叠部分大小
seperators = ['\n', '\n\n', '.', '?', '!', '。', '？', '！', ' ', '']  # 分隔符
split_threshold = 1000  # 超过多长才进行分割

# vector store
similarity_search_num = 3  # 向量匹配数量

# file history
file_history_path = './rag_example/chat_history'  # 历史记录的保存路径
os.makedirs(file_history_path, exist_ok=True)

# langchain config
langchain_config = {
    'configurable': {
        'session_id': 'user0'
    }
}