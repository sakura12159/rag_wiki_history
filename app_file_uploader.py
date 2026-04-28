import time
import streamlit as st

from knowledge_base import KnowledgeBaseService

st.title('美食资料上传')
uploaded_file = st.file_uploader(
    label='请上传单个 txt 文件',
    type=['txt'],  # 运行上传的文件类型
    accept_multiple_files=False  # 上传单个文件
)

if 'service' not in st.session_state:
    st.session_state['service'] = KnowledgeBaseService()

if uploaded_file is not None:
    file_name = uploaded_file.name
    file_size = uploaded_file.size
    file_type = uploaded_file.type

    st.subheader('已上传的文件：')
    st.write(f'文件名：{file_name} | 文件类型：{file_type} | 文件大小：{file_size / 1024:.2f} KB')

    text = uploaded_file.getvalue().decode('utf-8')
    with st.spinner('文档正在上传中'):
        time.sleep(1)
        res = st.session_state['service'].upload_by_str(text, file_name)
        st.write(res)
