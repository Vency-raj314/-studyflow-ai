import streamlit as st
from datetime import date, timedelta
import pandas as pd

st.set_page_config(page_title="StudyFlow AI", page_icon="🎯", layout="wide")

if "tasks" not in st.session_state:
    st.session_state.tasks = [
        {"task": "Revise Machine Learning", "subject": "AI/ML", "due": date.today() + timedelta(days=1), "priority": "High", "done": False},
        {"task": "Complete Python practice", "subject": "Programming", "due": date.today() + timedelta(days=3), "priority": "Medium", "done": False},
        {"task": "Review project presentation", "subject": "Project", "due": date.today() + timedelta(days=5), "priority": "Low", "done": True},
    ]

st.title("🎯 StudyFlow AI")
st.caption("A lightweight smart study planner that helps students organize tasks and focus on what matters.")

tasks = st.session_state.tasks
total = len(tasks)
completed = sum(t["done"] for t in tasks)
overdue = sum(not t["done"] and t["due"] < date.today() for t in tasks)

c1, c2, c3 = st.columns(3)
c1.metric("Total tasks", total)
c2.metric("Completed", completed)
c3.metric("Overdue", overdue)

st.progress(completed / total if total else 0, text=f"Overall progress: {int(completed / total * 100) if total else 0}%")

tab1, tab2, tab3 = st.tabs(["➕ Add a task", "📋 My planner", "🧠 Smart study tips"])

with tab1:
    with st.form("add_task", clear_on_submit=True):
        task_name = st.text_input("Task name", placeholder="e.g. Prepare hackathon pitch")
        subject = st.text_input("Subject / category", placeholder="e.g. Project")
        due = st.date_input("Due date", value=date.today() + timedelta(days=1))
        priority = st.selectbox("Priority", ["High", "Medium", "Low"])
        submitted = st.form_submit_button("Add task", type="primary")
        if submitted:
            if task_name.strip():
                tasks.append({"task": task_name.strip(), "subject": subject.strip() or "General", "due": due, "priority": priority, "done": False})
                st.success("Task added to your planner!")
                st.rerun()
            else:
                st.error("Please enter a task name.")

with tab2:
    if not tasks:
        st.info("No tasks yet. Add your first task in the Add a task tab.")
    else:
        order = {"High": 0, "Medium": 1, "Low": 2}
        sorted_tasks = sorted(enumerate(tasks), key=lambda x: (x[1]["done"], x[1]["due"], order[x[1]["priority"]]))
        for idx, task in sorted_tasks:
            left, middle, right = st.columns([5, 2, 2])
            with left:
                label = f"~~{task['task']}~~" if task["done"] else task["task"]
                st.markdown(f"**{label}**  \n{task['subject']} · Due {task['due'].strftime('%d %b %Y')}")
            with middle:
                st.markdown(f"**{task['priority']} priority**")
                if not task["done"] and task["due"] < date.today():
                    st.error("Overdue")
                elif not task["done"] and task["due"] == date.today():
                    st.warning("Due today")
            with right:
                new_done = st.checkbox("Completed", value=task["done"], key=f"done_{idx}")
                if new_done != task["done"]:
                    tasks[idx]["done"] = new_done
                    st.rerun()
        if st.button("Clear completed tasks"):
            st.session_state.tasks = [t for t in tasks if not t["done"]]
            st.rerun()

with tab3:
    st.subheader("Your focus plan")
    pending = [t for t in tasks if not t["done"]]
    if not pending:
        st.success("Everything is complete. Great work!")
    else:
        top = sorted(pending, key=lambda t: ({"High": 0, "Medium": 1, "Low": 2}[t["priority"]], t["due"]))[0]
        st.info(f"Start with **{top['task']}** ({top['priority']} priority), due {top['due'].strftime('%d %b')}.")
        high_count = sum(t["priority"] == "High" for t in pending)
        st.write(f"You have **{len(pending)} pending tasks**, including **{high_count} high-priority** tasks.")
        st.markdown("- Try a 25-minute focused study session.\n- Take a 5-minute break between sessions.\n- Break large assignments into smaller tasks.\n- Review your plan at the end of each day.")

st.divider()
st.caption("Demo project · Tasks are stored in the current Streamlit session and reset when the session ends.")
