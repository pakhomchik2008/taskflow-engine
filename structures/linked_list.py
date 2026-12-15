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
        for index,task in enumerate(self.tasks):
            if task.id == id:
                del self.tasks[index]
        return  f'\n\nDictionary with index {id} is deleted. Updated one: \n {self.tasks}'

    def display_current_status(self, id):
        task = self.find_by_id(id)
        if task is None: 
            return f'your id {id} is not correct'
        return f"the status of the task requested - '{task.status}'"

    def update_task(self,id,something,some_value):  
        something = something.lower().strip().replace(' ', '_')
        def validate(task,something,some_value):
            allowed = {
                'name': str,
                'duration': int,
                'remaining duration': int,
                'status':str,
                'retries':int
            }
            if something in allowed:
                if isinstance(some_value, allowed[something.lower()]):
                    if something.lower() in ['id', 'status']:
                        return 'cannot change id'
                    elif something == 'duration' and some_value<=0:
                        return 'duration must be positive'
                    elif something.lower() == 'remaining_duration' and not 0<=some_value<=task.duration:
                        return 'remaining duration must be within the limits'
                    elif something == 'retries' and some_value<0:
                        return 'retry value must be positive'
                    elif something == 'status' and {some_value}not in ['pending','approved','done','not done']:
                        return 'status provided is not as it should be'
                    elif not isinstance(some_value,allowed[something]):
                        return 'Invalid type'
                    elif something == 'duration' and some_value<task.remaining_duration:
                        return 'incorrect duration'
                    else:
                        setattr(task,something,some_value)
                        return f'updated: {self.tasks}'                
            
        
        task = self.find_by_id(id)
        if task is None:
            return 'Your id is out of range'
        else:
            return validate(task,something,some_value)
            

            
    def __str__(self):
        result = ''
        for task in self.tasks:
            result+=f'\n{str(task)}'
        return ''.join(result)


new_task = TaskManager()
new_task.create_task(21, 'task1', 10, 10, 'pending', 0)
new_task.create_task(2, 'task2', 20, 20, 'not pending', 0)
new_task.create_task(3, 'task2', 20, 20, 'pending', 0)
print(new_task.update_task(21,'duration',15))
print(new_task)


