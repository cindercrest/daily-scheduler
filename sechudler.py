from datetime import datetime
import random
schedule = [
    {"time": "7:00 AM", "task": "Wake up and get ready", "done": False},
    {"time": "8:30 AM", "task": "Leave for college", "done": False},
    {"time": "3:00 PM", "task": "Lunch and relax", "done": False},
    {"time": "4:00 PM", "task": "DO college work,other subjects", "done": False},
    {"time": "6:00 PM", "task": "Tea and walk", "done": False},
    {"time": "6:45 PM", "task": "CS study + project planning + leetcode", "done": False},
    {"time": "8:00 PM", "task": "Dinner", "done": False},
    {"time": "8:30 PM", "task": "Build projects", "done": False},
]
reminders =[
    "You completely depend on others. That ends only if you build something today.",
    "You would not want this environment for your entire life. Work is the only exit.",
    "Do not go back to the days where you hate yourself when you look back.",
]
def show_reminders():
    print("\n🔔 Reality Check:")
    print(random.choice(reminders))
    print()


def show_current_task():
    now = datetime.now().strftime("%I:%M %p")
    print(f"🕐 Current time: {now}")
    
    times = [task["time"] for task in schedule]
    current_task = schedule[0]
    
    for task in schedule:
        task_time = datetime.strptime(task["time"], "%I:%M %p")
        if datetime.strptime(now, "%I:%M %p") >= task_time:
            current_task = task
    
    status = "✅ Done" if current_task["done"] else "⬜ Pending"
    print(f"📌 You should be on: {current_task['time']} — {current_task['task']} [{status}]\n")    



def show_schedule():
    print("\nYour Schedule for today is\n")
    for i,task in enumerate(schedule):
        status ="✅" if task["done"] else "⬜"
        print(f"{i+1}. {status} {task['time']}-{task['task']}")

def mark_done(task_number):
    index = task_number-1
    schedule[index]["done"] = True
    print(f"\n✅ Marked '{schedule[index]['task']}' as done!")

show_reminders()

show_current_task()

show_schedule()

print("\nEnter task number to be marked as done OR 0 to exit:")

while True:
    choice = int(input("> "))
    if choice == 0:
        break
    mark_done(choice)
    show_schedule()
