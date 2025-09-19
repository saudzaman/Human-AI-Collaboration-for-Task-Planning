import json

# Mock Dataset of project tasks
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
    """Generate a simple topological order of tasks based on dependencies."""
    plan = []
    completed_tasks = set()
    task_ids = list(tasks.keys())

    while len(completed_tasks) < len(task_ids):
        for task_id in task_ids:
            if task_id not in completed_tasks:
                deps = tasks[task_id]['dependencies']
                if all(dep in completed_tasks for dep in deps):
                    plan.append(task_id)
                    completed_tasks.add(task_id)
                    break
        else:
            print("Error: Circular dependency detected.")
            return None
    return plan

def display_timeline(ordered_tasks, tasks):
    """Print project tasks week by week based on available hours."""
    print("\n--- Proposed Project Timeline ---")
    current_week = 1
    used_hours = 0
    print(f"\nWeek {current_week}:")

    for tid in ordered_tasks:
        task = tasks[tid]
        duration = task['duration']
        if used_hours + duration > HOURS_PER_WEEK:
            current_week += 1
            if current_week > MAX_WEEKS:
                print("\n⚠️ WARNING: Plan exceeds maximum allowed weeks!")
            print(f"\nWeek {current_week}:")
            used_hours = 0
        print(f"  - {tid}: {task['name']} ({duration}h)")
        used_hours += duration

    print("\n-------------------------------\n")

def main():
    print("🤖 Welcome to the Agentic Project Planner!")
    plan = generate_initial_plan(TASKS)
    if plan:
        display_timeline(plan, TASKS)
    else:
        print("❌ Failed to generate a plan.")

if __name__ == "__main__":
    main()
