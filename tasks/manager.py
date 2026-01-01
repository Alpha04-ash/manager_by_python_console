import uuid

class TaskManager:
    def __init__(self):
        self.tasks = {}

    def add_task(self, title, priority="Medium", description=""):
        task_id = str(uuid.uuid4())[:8]
        self.tasks[task_id] = {
            "id": task_id,
            "title": title,
            "description": description,
            "priority": priority,
            "status": "Pending"
        }
        return task_id

    def get_task(self, task_id):
        return self.tasks.get(task_id)

    def get_all_tasks(self, filter_status=None):
        if filter_status:
            return [t for t in self.tasks.values() if t["status"] == filter_status]
        return list(self.tasks.values())

    def update_task(self, task_id, **kwargs):
        if task_id in self.tasks:
            self.tasks[task_id].update(kwargs)
            return True
        return False

    def delete_task(self, task_id):
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def mark_completed(self, task_id):
        return self.update_task(task_id, status="Completed")

    def get_priority_summary(self):
        summary = {"High": 0, "Medium": 0, "Low": 0}
        for task in self.tasks.values():
            prio = task["priority"]
            if prio in summary:
                summary[prio] += 1
        return summary
