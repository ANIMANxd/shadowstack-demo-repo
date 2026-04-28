# import json
# import hashlib
# from datetime import datetime
# from typing import List, Dict, Optional
# from dataclasses import dataclass, asdict
# from enum import Enum

# class TaskStatus(Enum):
#     PENDING = "pending"
#     IN_PROGRESS = "in_progress"
#     COMPLETED = "completed"
#     FAILED = "failed"

# @dataclass
# class Task:
#     id: str
#     title: str
#     description: str
#     status: TaskStatus
#     created_at: str
#     updated_at: str
#     priority: int

# class TaskManager:
#     def __init__(self, filename: str = "tasks.json"):
#         self.filename = filename
#         self.tasks: List[Task] = []
#         self.load_tasks()
    
#     def load_tasks(self) -> None:
#         try:
#             with open(self.filename, 'r') as f:
#                 data = json.load(f)
#                 self.tasks = [Task(**task) for task in data]
#         except FileNotFoundError:
#             self.tasks = []
    
#     def save_tasks(self) -> None:
#         with open(self.filename, 'w') as f:
#             json.dump([asdict(task) for task in self.tasks], f, indent=2)
    
#     def create_task(self, title: str, description: str, priority: int = 1) -> Task:
#         task_id = hashlib.md5(f"{title}{datetime.now()}".encode()).hexdigest()[:8]
#         now = datetime.now().isoformat()
#         task = Task(id=task_id, title=title, description=description, 
#                     status=TaskStatus.PENDING, created_at=now, updated_at=now, priority=priority)
#         self.tasks.append(task)
#         self.save_tasks()
#         return task
    
#     def update_task_status(self, task_id: str, status: TaskStatus) -> Optional[Task]:
#         task = next((t for t in self.tasks if t.id == task_id), None)
#         if task:
#             task.status = status
#             task.updated_at = datetime.now().isoformat()
#             self.save_tasks()
#         return task
    
#     def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
#         return sorted([t for t in self.tasks if t.status == status], key=lambda x: x.priority, reverse=True)
    
#     def delete_task(self, task_id: str) -> bool:
#         self.tasks = [t for t in self.tasks if t.id != task_id]
#         self.save_tasks()
#         return True

# if __name__ == "__main__":
#     manager = TaskManager()
#     task1 = manager.create_task("Learn Python", "Master async programming", priority=3)
#     task2 = manager.create_task("Build API", "Create REST endpoints", priority=2)
#     manager.update_task_status(task1.id, TaskStatus.IN_PROGRESS)
#     print("Pending tasks:", manager.get_tasks_by_status(TaskStatus.PENDING))