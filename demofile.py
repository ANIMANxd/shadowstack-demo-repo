import json
from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum


class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass
class Task:
    id: int
    title: str
    description: str
    priority: Priority
    completed: bool = False


class TaskManager:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: str, priority: Priority) -> Task:
        task = Task(
            id=self.next_id,
            title=title,
            description=description,
            priority=priority
        )
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, **kwargs) -> bool:
        task = self.get_task(task_id)
        if task is None:
            return False
        
        for key, value in kwargs.items():
            if hasattr(task, key):
                setattr(task, key, value)
        return True

    def delete_task(self, task_id: int) -> bool:
        self.tasks = [t for t in self.tasks if t.id != task_id]
        return len(self.tasks) < len([t for t in self.tasks if t.id != task_id])

    def get_tasks_by_priority(self, priority: Priority) -> List[Task]:
        return [t for t in self.tasks if t.priority == priority]

    def mark_completed(self, task_id: int) -> bool:
        task = self.get_task(task_id)
        if task:
            task.completed = True
            return True
        return False

    def get_pending_tasks(self) -> List[Task]:
        return [t for t in self.tasks if not t.completed]

    def export_to_json(self) -> str:
        data = []
        for task in self.tasks:
            data.append({
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'priority': task.priority.name,
                'completed': task.completed
            })
        return json.dumps(data, indent=2)


if __name__ == "__main__":
    manager = TaskManager()
    
    manager.add_task("Learn Python", "Complete Python fundamentals course", Priority.HIGH)
    manager.add_task("Read documentation", "Read FastAPI docs", Priority.MEDIUM)
    manager.add_task("Write tests", "Unit tests for core module", Priority.MEDIUM)
    manager.add_task("Code review", "Review team's pull requests", Priority.LOW)
    
    manager.mark_completed(1)
    
    print("All Tasks:")
    print(manager.export_to_json())
    
    print("\nHigh Priority Tasks:")
    for task in manager.get_tasks_by_priority(Priority.HIGH):
        print(f"- {task.title}: {task.description}")
    
    print("\nPending Tasks:")
    for task in manager.get_pending_tasks():
        print(f"- {task.title} (Priority: {task.priority.name})")
