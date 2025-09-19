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
            print("Error: Circular dependency or missing task.")
            return None
    return plan

def display_timeline(ordered_tasks, tasks):
    print("\n--- Proposed Project Timeline ---")
    current_week = 1
    hours_in_week = 0
    print(f"\nWeek {current_week}:")

    for task_id in ordered_tasks:
        task = tasks[task_id]
        duration = task['duration']

        if hours_in_week + duration > HOURS_PER_WEEK:
            current_week += 1
            if current_week > MAX_WEEKS:
                print(f"\n⚠️ WARNING: Timeline exceeds {MAX_WEEKS} weeks.")
            print(f"\nWeek {current_week}:")
            hours_in_week = 0

        print(f"  - {task_id}: {task['name']} ({duration}h)")
        hours_in_week += duration

    print("\n-------------------------------")

def handle_user_feedback(ordered_tasks, tasks):
    while True:
        print("\nCommands:")
        print("  prioritize <TaskID>")
        print("  move <TaskID1> after <TaskID2>")
        print("  save")
        print("  exit")

        command = input("> ").lower().strip()

        if command == "exit":
            break
        elif command.startswith("prioritize"):
            parts = command.split()
            if len(parts) == 2 and parts[1].upper() in tasks:
                task_id = parts[1].upper()
                if task_id in ordered_tasks:
                    ordered_tasks.remove(task_id)
                    ordered_tasks.insert(0, task_id)
                    print(f"✅ Prioritized {task_id}.")
            else:
                print("❌ Invalid prioritize command.")
        elif command.startswith("move"):
            parts = command.split()
            if len(parts) == 4 and parts[2] == "after":
                t1, t2 = parts[1].upper(), parts[3].upper()
                if t1 in ordered_tasks and t2 in ordered_tasks:
                    ordered_tasks.remove(t1)
                    idx = ordered_tasks.index(t2)
                    ordered_tasks.insert(idx + 1, t1)
                    print(f"✅ Moved {t1} after {t2}.")
                else:
                    print("❌ One of the tasks not found.")
            else:
                print("❌ Invalid move command.")
        elif command == "save":
            with open("timeline.json", "w") as f:
                json.dump(ordered_tasks, f, indent=2)
            print("💾 Timeline saved to timeline.json")
        else:
            print("❌ Unknown command.")

    return ordered_tasks

def main():
    print("🤖 Welcome to the Agentic Project Planner!")

    initial_plan = generate_initial_plan(TASKS)
    if not initial_plan:
        return

    display_timeline(initial_plan, TASKS)

    final_plan = handle_user_feedback(initial_plan, TASKS)

    print("\n📌 Final Timeline:")
    display_timeline(final_plan, TASKS)

if __name__ == "__main__":
    main()
