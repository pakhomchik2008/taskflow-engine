class Task:
    def __init__(self):
        self.id = id
        self.name = None
        self.duration = None
        self.remaining_duration = None
        self.status = None
        self.retries = None
        


class TaskManager:

    def __init__(self):
        
        self.tasks = [] #add a task storage to store the tasks in a list (it will be used to store the tasks in a list)
        # taken from the Task class and store it in the task_storage variable)

    def create_task(self, id, name, duration, remaining_duration, status, retries):
        new_task = Task()
        self.id = id
        self.name = name
        self.duration = duration
        self.remaining_duration = remaining_duration
        self.status = status
        self.retries = retries
        if any(task['id'] == id for task in self.tasks):
            return f'task with id {id} already exists'
        else:
            tasks = self.tasks
            tasks.append({'id': new_task.id, 'name': new_task.name, 'duration': new_task.duration, 'remaining_duration': new_task.remaining_duration, 'status': new_task.status, 'retries': new_task.retries})
            return f'task is created and stored: \n {list(tasks)}'


    def id_exists(self,id):
        for task in self.tasks:
            if task['id'] == id:
                return True
        return False

    
    def find_by_id(self,id):
        for task in self.tasks:
            if task['id'] == id:
                return f'found! \n{task}'
        return f'Task by given index {id} not found'

    def show(self):
        new = [{}]
        for item in self.tasks:
            print(item)
    
    def show_by_index(self,id):
        for item in self.tasks:
            if item['id'] == id:
                return item


    def remove_task(self,id):
        if id>len(self.tasks):
            return 'id is more than the length of the task storage'
        del self.tasks[id]
        return  f'\n\nDictionary with index {id} is deleted. Updated one: \n {self.task_storage.tasks}'

    def display_current_status(self, id):
        if id>len(self.tasks):
            return 'id is more than the length of the task storage'
        return f"the status of the task requested - '{self.task_storage.tasks[id]['status']}'"

    def update_task(self, id, something):
        question = input('what exactly u want to edit? ').lower().replace(' ', '_')

        for task in self.tasks:
            if task['id'] == id:
                if question not in task:
                    return f'no such field: {question}'
                task[question] = something
                return f'Completed! Your new task portfolio: \n{self.tasks}'
        return 'something is wrong in your input'
            
    def __str__(self):
        result = ''
        tasks = self.tasks
        if not tasks:
            return 'no tasks'
        for key in tasks[0]:
            result += f'{key:<20}'
        result += '\n' + '-' * 110 + '\n'
        for task in tasks:
            for value in task.values():
                result += f'{str(value):<20}'
            result += '\n'
        return result


new_task = TaskManager()
new_task.create_task(1, 'task1', 10, 10, 'pending', 0)
new_task.create_task(2, 'task2', 20, 20, 'not pending', 0)
new_task.create_task(3, 'task2', 20, 20, 'pending', 0)
print(new_task.update_task(1,100))

