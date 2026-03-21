import time

import streamlit as st

if "count" not in st.session_state:
    st.session_state['count'] = 1
if "message" not in st.session_state:
    st.session_state['message'] = []

# 標題
st.title("AI Demo")

# 分隔線
st.divider()

# 對話框
question = st.chat_input("輸入問題")

if question:
    #記錄對話
    st.session_state['message'].append({"role":"user", "content":question})

    for message in st.session_state['message']:
        st.chat_message(message['role']).markdown(message['content'])

    # 思考延遲
    with st.spinner("思考中..."):
        time.sleep(2)
        response = f"我不知道 {st.session_state['count']}"
        st.session_state['message'].append({"role":"assistant", "content":response})
        st.session_state['count'] += 1
        st.chat_message("assistant").markdown(response)