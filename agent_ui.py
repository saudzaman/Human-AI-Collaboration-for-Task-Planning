import streamlit as st
import json

# Mock Dataset
TASKS = {
    'T1': {'name': 'Research', 'duration': 8, 'dependencies': [], 'priority': 'High'},
    'T2': {'name': 'Data Analysis', 'duration': 6, 'dependencies': [], 'priority': 'Medium'},
    'T3': {'name': 'Agent Development', 'duration': 12, 'dependencies': ['T1'], 'priority': 'High'},
    'T4': {'name': 'Testing and Refinement', 'duration': 10, 'dependencies': ['T3'], 'priority': 'High'},
    'T5': {'name': 'Documentation', 'duration': 4, 'dependencies': ['T4'], 'priority': 'Low'},
    'T6': {'name': 'UI Design', 'duration': 10, 'dependencies': ['T1'], 'priority': 'Medium'},
    'T7': {'name': 'Backend API Design', 'duration': 8, 'dependencies': ['T1'], 'priority': 'High'},
    'T8': {'name': 'UI Implementation', 'duration': 15, 'dependencies': ['T6'], 'priority': 'Medium'},
    'T9': {'name': 'Backend API Implementation', 'duration': 20, 'dependencies': ['T7'], 'priority': 'High'},
    'T10': {'name': 'Integration', 'duration': 12, 'dependencies': ['T8', 'T9'], 'priority': 'High'},
    'T11': {'name': 'User Acceptance Testing', 'duration': 8, 'dependencies': ['T10'], 'priority': 'Medium'},
    'T12': {'name': 'Deployment', 'duration': 5, 'dependencies': ['T11'], 'priority': 'High'},
}

MAX_WEEKS = 4
HOURS_PER_WEEK = 40

def generate_initial_plan(tasks):
    plan = []
    task_ids = list(tasks.keys())
    completed_tasks = set()

    while len(completed_tasks) < len(task_ids):
        for task_id in task_ids:
            if task_id not in completed_tasks:
                if all(dep in completed_tasks for dep in tasks[task_id]['dependencies']):
                    plan.append(task_id)
                    completed_tasks.add(task_id)
                    break
        else:
            return None
    return plan

def build_timeline(ordered_tasks, tasks):
    timeline = {}
    current_week = 1
    hours_in_week = 0
    timeline[current_week] = []

    for task_id in ordered_tasks:
        task = tasks[task_id]
        duration = task['duration']

        if hours_in_week + duration > HOURS_PER_WEEK:
            current_week += 1
            hours_in_week = 0
            timeline[current_week] = []

        timeline[current_week].append({
            "id": task_id,
            "name": task['name'],
            "hours": duration
        })
        hours_in_week += duration

    return timeline

# --- Streamlit App ---
st.title("🤖 Agentic Project Planner")
st.write("Plan your project collaboratively with AI + human feedback.")

# Session state to keep track of plan
if "plan" not in st.session_state:
    st.session_state.plan = generate_initial_plan(TASKS)

# Display current timeline
if st.session_state.plan:
    timeline = build_timeline(st.session_state.plan, TASKS)

    st.subheader("📅 Current Timeline")
    for week, tasks in timeline.items():
        st.markdown(f"### Week {week}")
        for t in tasks:
            st.write(f"- **{t['id']}**: {t['name']} ({t['hours']}h)")

# --- Controls ---
st.subheader("⚙️ Adjust Plan")

# Prioritize
task_to_prioritize = st.selectbox("Prioritize Task", [""] + list(TASKS.keys()))
if st.button("Prioritize"):
    if task_to_prioritize and task_to_prioritize in st.session_state.plan:
        st.session_state.plan.remove(task_to_prioritize)
        st.session_state.plan.insert(0, task_to_prioritize)
        st.success(f"✅ Task {task_to_prioritize} moved to the front!")

# Move
col1, col2 = st.columns(2)
with col1:
    t1 = st.selectbox("Task to Move", [""] + list(TASKS.keys()), key="move1")
with col2:
    t2 = st.selectbox("Move After Task", [""] + list(TASKS.keys()), key="move2")

if st.button("Move"):
    if t1 and t2 and t1 in st.session_state.plan and t2 in st.session_state.plan:
        st.session_state.plan.remove(t1)
        idx = st.session_state.plan.index(t2)
        st.session_state.plan.insert(idx + 1, t1)
        st.success(f"✅ Task {t1} moved after {t2}")

# Save
if st.button("💾 Save Timeline"):
    final_timeline = build_timeline(st.session_state.plan, TASKS)
    with open("timeline.json", "w") as f:
        json.dump(final_timeline, f, indent=2)
    st.download_button(
        "Download timeline.json",
        data=json.dumps(final_timeline, indent=2),
        file_name="timeline.json",
        mime="application/json"
    )
    st.success("Timeline saved as JSON!")

