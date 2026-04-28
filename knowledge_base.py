import hashlib

from datetime import datetime

from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

import config

def check_md5(md5_str: str) -> bool:
    # 检查字符串的 md5 值是否已经存在于文件中
    with open(config.md5_path, 'r', encoding='utf-8') as f:
        for line in f.readlines():
            if md5_str == line.strip():
                return True
    return False

def save_md5(md5_str) -> None:
    # 将字符串的 md5 值保存于文件中
    with open(config.md5_path, 'a', encoding='utf-8') as f:
        f.write(md5_str + '\n')

def get_md5(s: str, encoding: str = 'utf-8') -> str:
    # 获取字符串的 md5 值
    s_bytes = s.encode(encoding=encoding)
    md5_hex = hashlib.md5(s_bytes).hexdigest()
    return md5_hex

class KnowledgeBaseService:
    def __init__(self) -> None:
        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=config.embedding_model(**config.embedding_model_kwargs),
            persist_directory=config.persist_directory
        )
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            separators=config.seperators,
            length_function=len
        )

    def upload_by_str(self, s: str, filename: str) -> str:
        md5_hex = get_md5(s)

        if check_md5(md5_hex):
            return '内容已存在于数据库中'
        
        if len(s) < config.split_threshold:
            splitted_texts = [s]
        else:
            splitted_texts = self.splitter.split_text(s)

        metadata = {
            'source': filename,
            'created time': datetime.now().strftime('%Y-%m-%d | %H-%M-%S'),
            'operator': 'zxy'
        }
        self.vector_store.add_texts(splitted_texts, metadatas=[metadata for _ in splitted_texts])
        save_md5(md5_hex)
        return '成功将内容添加到数据库中'
