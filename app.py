# 파일명: app.py
import streamlit as st

st.set_page_config(page_title="💖 [하은이] 투두리스트", page_icon="📝", layout="centered")

# 초기 데이터
if "tasks" not in st.session_state:
    st.session_state.tasks = []

st.title("💖 [하은이] 투두리스트")

# 새 항목 입력
new_task = st.text_input("오늘 할 일을 입력해요:", key="input")

def add_task():
    st.session_state.tasks.append({"task": new_task, "done": False})
    st.session_state.input = ""  # 입력창 초기화

def toggle_done(index):
    st.session_state.tasks[index]["done"] = not st.session_state.tasks[index]["done"]

def delete_task(index):
    st.session_state.tasks.pop(index)

# 추가 버튼
st.button("추가", on_click=add_task)

# 할 일 리스트 출력
for i, t in enumerate(st.session_state.tasks):
    col1, col2, col3 = st.columns([0.1, 0.7, 0.2])
    with col1:
        st.checkbox("", value=t["done"], key=f"chk{i}", on_change=toggle_done, args=(i,))
    with col2:
        task_text = t["task"]
        if t["done"]:
            task_text = f"~~{task_text}~~"
        st.write(task_text)
    with col3:
        st.button("삭제", key=f"del{i}", on_click=delete_task, args=(i,))