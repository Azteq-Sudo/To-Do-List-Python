import os

name = "TodoList.txt"

def load_tasks():
    if not os.path.exists(name):
        return []
    with open(name, "r", encoding="utf-8") as f:
        lines = [line.rstrip("\n") for line in f]
    # lines are "0|Buy milk" where 0=not done, 1=done
    tasks = []
    for line in lines:
        if not line:
            continue
        parts = line.split("|", 1)
        if len(parts) == 2:
            done = parts[0] == "1"
            text = parts[1]
        else:
            done = False
            text = parts[0]
        tasks.append((done, text))
    return tasks

def save_tasks(tasks):
    with open(name, "w", encoding="utf-8") as f:
        for done, text in tasks:
            f.write(f"{'1' if done else '0'}|{text}\n")

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.\n")
        return
    print("\nTo-Do List:")
    for i, (done, text) in enumerate(tasks, start=1):
        mark = "✔" if done else " "
        print(f"{i:2}. [{mark}] {text}")
    print()

def add_task(tasks):
    text = input("New task: ").strip()
    if text:
        tasks.append((False, text))
        save_tasks(tasks)
        print("Added.\n")
    else:
        print("Nothing added.\n")

def mark_done(tasks):
    show_tasks(tasks)
    try:
        n = int(input("Mark which number done? ")) - 1
        if 0 <= n < len(tasks):
            done, text = tasks[n]
            tasks[n] = (True, text)
            save_tasks(tasks)
            print("Marked done.\n")
        else:
            print("Invalid number.\n")
    except ValueError:
        print("That's not a number.\n")

def delete_task(tasks):
    show_tasks(tasks)
    try:
        n = int(input("Delete which number? ")) - 1
        if 0 <= n < len(tasks):
            tasks.pop(n)
            save_tasks(tasks)
            print("Deleted.\n")
        else:
            print("Invalid number.\n")
    except ValueError:
        print("That's not a number.\n")

def menu():
    tasks = load_tasks()
    while True:
        print("Commands: (v)iew  (a)dd  (d)one  (r)emove  (q)uit")
        cmd = input("Choose: ").strip().lower()
        if cmd in ("v", "view"):
            show_tasks(tasks)
        elif cmd in ("a", "add"):
            add_task(tasks)
        elif cmd in ("d", "done"):
            mark_done(tasks)
        elif cmd in ("r", "remove", "del"):
            delete_task(tasks)
        elif cmd in ("q", "quit"):
            print("Bye!")
            break
        else:
            print("Unknown command.\n")

if __name__ == "__main__":
    menu()