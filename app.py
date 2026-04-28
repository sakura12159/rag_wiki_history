import streamlit as st

import config
from rag import RagService

st.title('历史知识 Bot')
st.divider()  # 分隔线

if 'messages' not in st.session_state:
    st.session_state['messages'] = [{'role': 'ai', 'content': '你好，有什么可以帮您？'}]

if 'rag' not in st.session_state:
    st.session_state['rag'] = RagService()

for message in st.session_state['messages']:
    st.chat_message(message['role']).write(message['content'])

prompt = st.chat_input()
if prompt:
    st.chat_message('human').write(prompt)
    st.session_state['messages'].append({'role': 'human', 'content': prompt})

    with st.spinner('AI 生成中...'):
        stream = st.session_state['rag'].chain.stream({'input': prompt}, config=config.langchain_config)

    content = []

    def catch_output(stream, content):
        # 截获文件流中的内容
        for chunk in stream:
            content.append(chunk)
            yield chunk

    st.chat_message('ai').write_stream(catch_output(stream, content))
    st.session_state['messages'].append({'role': 'ai', 'content': ''.join(content)})
