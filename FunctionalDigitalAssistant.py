def reducer(state, command):
    tasks = state['tasks']
    history = state['commands_history']
    index = state['history_index']

    cmd_type = command['type']

    if cmd_type == 'add':
        new_task = {'text': command['text'], 'completed': False}
        new_tasks = tasks + [new_task]
        new_history = history[:index] + [command]
        return {'tasks': new_tasks, 'commands_history': new_history, 'history_index': index + 1}

    if cmd_type == 'remove':
        i = command['index'] - 1
        if 0 <= i < len(tasks):
            new_tasks = tasks[:i] + tasks[i+1:]
            new_history = history[:index] + [command]
            return {'tasks': new_tasks, 'commands_history': new_history, 'history_index': index + 1}
        return state

    if cmd_type == 'toggle':
        i = command['index'] - 1
        if 0 <= i < len(tasks):
            toggled_task = dict(tasks[i])
            toggled_task['completed'] = not toggled_task['completed']
            new_tasks = tasks[:i] + [toggled_task] + tasks[i+1:]
            new_history = history[:index] + [command]
            return {'tasks': new_tasks, 'commands_history': new_history, 'history_index': index + 1}
        return state

    if cmd_type == 'undo':
        if index > 0:
            new_index = index - 1
            new_tasks = replay(history[:new_index])
            return {'tasks': new_tasks, 'commands_history': history, 'history_index': new_index}
        return state

    if cmd_type == 'redo':
        if index < len(history):
            new_index = index + 1
            new_tasks = replay(history[:new_index])
            return {'tasks': new_tasks, 'commands_history': history, 'history_index': new_index}
        return state

    return state


def replay(commands):
    state = {'tasks': [], 'commands_history': [], 'history_index': 0}
    for cmd in commands:
        state = reducer(state, cmd)
    return state['tasks']


def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        for i, task in enumerate(tasks, start=1):
            mark = '✓' if task['completed'] else ' '
            print(f"{i}. [{mark}] {task['text']}")



state = {'tasks': [], 'commands_history': [], 'history_index': 0}

print("Welcome to your To-Do List! What would you like to do?")
print("add, remove, toggle, undo, redo, view, exit")

while True:
    inp = input("> ")
    if not inp:
        continue

    parts = inp.split(maxsplit=1)
    cmd = parts[0].lower()

    arg = parts[1] if len(parts) > 1 else None

    if cmd == 'add':
         taskToBeAdded=input("What task would you like to add? ")
         state = reducer(state, {'type': 'add', 'text': taskToBeAdded})
         print_tasks(state['tasks'])

    elif cmd == 'remove':
        taskToBeRemoved=input("What task would you like to remove? (Enter its index) ")
        if taskToBeRemoved.isdigit():
            state = reducer(state, {'type': 'remove', 'index': int(taskToBeRemoved)})
            print_tasks(state['tasks'])
        else:
            print("Invalid input!")
            continue

    elif cmd == 'toggle':
        taskToBeToggled=input("What task would you like to toggle? (Enter its index)")
        if taskToBeToggled.isdigit():
            state = reducer(state, {'type': 'toggle', 'index': int(taskToBeToggled)})
            print_tasks(state['tasks'])
        else:
            print("Invalid input!")
            continue

    elif cmd == 'undo':
         state = reducer(state, {'type': 'undo'})
         print_tasks(state['tasks'])

    elif cmd == 'redo':
         state = reducer(state, {'type': 'redo'})
         print_tasks(state['tasks'])

    elif cmd == 'view':
           print_tasks(state['tasks'])

    elif cmd == 'exit':
        print("Goodbye!")
        break

    else:
         print("Invalid command. Try: add, remove, toggle, undo, redo, view, exit")



