from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

import config
from vector_store import VectorStoreService
from temporary_history_store import get_history
# from file_history_store import get_history


class RagService:
    def __init__(self) -> None:
        self.vector_service = VectorStoreService()
        self.prompt_template = ChatPromptTemplate.from_messages([
            ('system', '根据用户输入与参考资料进行回复，参考资料为：{reference}，回复中不要提到“参考资料”。'),
            ('system', '如果有历史对话记录，可以结合其进行回复，历史记录如下：\n'),
            MessagesPlaceholder('history'),
            ('human', '{input}')
        ])
        self.chat_model = config.chat_model(**config.chat_model_kwargs)
        self.chain = self._get_chain()

    def _get_chain(self):

        def _format_func(documents):
            if not documents:
                return '无'
            ret = []
            for document in documents:
                ret.append(f'文档内容：{document.page_content}\n文档元数据：{document.metadata}\n\n')
            return '\n'.join(ret)

        def _print_prompt(prompt_value):
            print('*' * 50)
            print(prompt_value.to_string())
            print('*' * 50)
            return prompt_value

        def _get_input(input_dict):
            return input_dict['input']
        
        def _reorganize_input(input_dict):
            new_dict = {}
            new_dict['input'] = input_dict['input']['input']
            new_dict['history'] = input_dict['input']['history']
            new_dict['reference'] = input_dict['reference']
            return new_dict
        
        chain = {
            'input': RunnablePassthrough(), 
            'reference': RunnableLambda(_get_input) | self.vector_service.get_retriever() | RunnableLambda(_format_func)
        } | RunnableLambda(_reorganize_input) \
          | self.prompt_template \
          | self.chat_model \
          | StrOutputParser()
        
        chain_with_history = RunnableWithMessageHistory(
            chain,
            get_session_history=get_history,
            input_messages_key='input',
            history_messages_key='history'
        )
        return chain_with_history
