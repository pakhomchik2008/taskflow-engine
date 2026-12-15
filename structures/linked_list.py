class Task:
    def __init__(self,id, name, duration, remaining_duration, status, retries):
        self.id = id
        self.name = name
        self.duration = duration
        self.remaining_duration = remaining_duration
        self.status = status
        self.retries = retries

    def __repr__(self):
        return (f"Task(id={self.id}, name={self.name!r}, duration={self.duration} "
                f"remaining={self.remaining_duration}, status={self.status!r}, retries={self.retries})")

        
class TaskManager:

    def __init__(self,):
        self.tasks = [] #add a task storage to store the tasks in a list (it will be used to store the tasks in a list)
        # taken from the Task class and store it in the task_storage variable)

    def create_task( self,id, name, duration, remaining_duration, status, retries):
        task = Task(id, name, duration, remaining_duration, status, retries)
        if any(task.id == id for task in self.tasks):
            return f'task with id {id} already exists'
        else:
            self.tasks.append(task)
            return f'task is created and stored: \n {list(self.tasks)}'


    def id_exists(self,id):
        task = self.find_by_id(id)
        if task is not None:
            return True
        return False

    
    def find_by_id(self,id):
        for task in self.tasks:
            if task.id == id:
                return task
        return None

    def show(self):
        for item in self.tasks:
            print(item)
    
    def show_by_index(self,id):
        for item in self.tasks:
            if item.id == id:
                return item


    def remove_task(self,id):
        task = self.find_by_id(id)
        if task is None: 
            return f'your id {id} is not correct'
        del self.tasks[id]
        return  f'\n\nDictionary with index {id} is deleted. Updated one: \n {self.tasks}'

    def display_current_status(self, id):
        task = self.find_by_id(id)
        if task is None: 
            return f'your id {id} is not correct'
        return f"the status of the task requested - '{task.status}'"

    def update_task(self, id, something):
        question = input('what exactly u want to edit? ').lower().replace(' ', '_')
        for task in self.tasks:
            if task.id == id:
                if question not in task:
                    return f'no such field: {question}'
                task[question] = something
                return f'Completed! Your new task portfolio: \n{self.tasks}'
        return 'something is wrong in your input'

    def update_task_updated(self,id,something,some_value):  #
        task = self.find_by_id(id)
        if task is None:
            return 'Your id is out of range'
        else:
            if (something.lower() == 'id' or something.lower() == 'duration' or something.lower() == 'retries') and some_value != int:
                return 'the value u inserted is not due to a format'
            elif (something.lower() == 'name' or something.lower() == 'status') and some_value != str:
                return 'the value u inserted is not due to a format'
            else:
                setattr(task,something,some_value)
                return f'updated: {self.tasks}'
            

            
    def __str__(self):
        result = ''
        for task in self.tasks:
            result+=f'\n{str(task)}'
        return ''.join(result)


new_task = TaskManager()
new_task.create_task(1, 'task1', 10, 10, 'pending', 0)
new_task.create_task(2, 'task2', 20, 20, 'not pending', 0)
new_task.create_task(3, 'task2', 20, 20, 'pending', 0)
print(new_task.update_task_updated(2,'duration','404'))
print(new_task)


