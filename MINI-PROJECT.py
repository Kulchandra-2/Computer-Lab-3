def add_task(task_list, task_name):
task = {"name": task_name, "completed": False}
return task_list + [task]

#function to list only incomplete tasks
def list_pending(task_list):
return(list(filter(lambda task: not task["completed"], task_list)))

#function to mark all tasks as complete using map
def complete_all(task_list):
return list(map(lambda task: {**task, "completed": True}, task_list))

#function to search tasks by keywords using filter and lambda
def search_tasks(task_list, keyword):
return list(filter(lambda task: keyword.lower() in task["name"].lower(), task_li

#sample workflow
tasks = []
 
