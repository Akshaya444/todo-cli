tasks = []
print('To-Do App')
def add_task(task):
    tasks.append(task)
def view_tasks():
    for t in tasks:
        print(t)
def delete_task(task):
    tasks.remove(task)
