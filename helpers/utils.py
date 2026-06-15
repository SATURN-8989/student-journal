import os

def print_header(title):
    print("=" * 40)
    print(f"--- {title} ---")
    print("=" * 40)
    print()

def read_tasks(filename="data/tasks.txt"):
    if not os.path.exists(filename):
        return ["Список задач пуст."]
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]
