def simulate_actions(actions):
    print("Simulation starts")
    for action in actions:
        task = action.get("task", "").lower()

        if "email" in task:
            print("📧 Sending email...")
        elif "meeting" in task:
            print("📅 Scheduling meeting...")
        else:
            print(f"⚙️ Task noted: {task}")