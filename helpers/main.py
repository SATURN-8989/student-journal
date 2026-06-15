from helpers.utils import print_header, read_tasks

def main():
    print_header("Student Task Journal")
    tasks = read_tasks()
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

if __name__ == "__main__":
    main()
