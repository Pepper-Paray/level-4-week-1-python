import json
from helpers import format_task  # importing from another file

# Function: read tasks from JSON file
def read_tasks(filename):
    with open(filename, "r") as file:
        return json.load(file)

# Function: write tasks back to JSON file
def write_tasks(filename, tasks):
    with open(filename, "w") as file:
        json.dump(tasks, file, indent=4)

# Main program logic
def main():
    filename = "tasks.json"

    tasks = read_tasks(filename)

    new_task = format_task("Finish Python assignment")

    tasks.append(new_task)

    write_tasks(filename, tasks)

    print("Task added successfully!")
    print("Current tasks:", tasks)

if __name__ == "__main__":
    main()
