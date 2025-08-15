class mangement:

    def __init__(self) -> None:
        self.task={}

    def add_task(self,task_name,priority,status):
        if task_name in self.task:
            return f"{task_name}is alrady exist in list "
        else:
            self.task[task_name]={'priority':priority,'status':status}
            return f"task {task_name} is succefully added "
    def view_all_task(self):

        if not self.task:
            return "today is no any task"    
        else:
            empty_list=[]
            for task_name,details in self.task.items():
                signle_task_add=f"''name'{task_name}:priority:{details['priority']},status:{details['stastus']}"
                empty_list.append(signle_task_add)
            return "\n".join(empty_list)
    def update_task(self,task_name,priority,status):
        if task_name not in self.task:
            return f"task  {task_name} not found in you tasks"        
        else:
            if priority:
                self.task[task_name]['priority']=priority
            if status:    
                self.task[task_name]['status']=status
            return f"task{task_name} is updated succefully"    

    def delete_task(self,task_name):
        if task_name in self.task:
           del self.task[task_name] 
           return f"task {task_name} is succefully deleted from the task list"       
        else:
            return f"task{task_name} is not found "
        
    def change_status(self,task_name):
        status=True
        if status:
            return f"task {task_name} is completed"   
        else:
            return f"task {task_name} is on pending"

def menu():
    """
    Display the main menu of the Contact Book app.
    :return: The user's menu choice as a string
    """
    print("\n--- task mangament Menu ---")
    print("1. Create task")
    print("2. View All task")
    print("3. Update task")
    print("4. Delete task")
    print("5. Search task")
    print("6. Count task")
    print("7. Exit")
    choice = input("Choose an option (1-7): ")
    return choice
def run_task_manegement():

    task=mangement()
    while True:
        choice=menu()
        if choice=="1":
            task_name=input("enter the task name")
            priority=input("enter the proirity")
            status=input("enter the status of the task")
            print(task.add_task(task_name,priority,status))


        


    
 