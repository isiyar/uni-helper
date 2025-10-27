import json
import os
from datetime import datetime


class TodoService:
    def __init__(self, path: str):
        self.path = path
        self._check_file()

    def _check_file(self):
        if not os.path.exists(self.path):
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump({}, f, ensure_ascii=False, indent=2)

    def _load(self) -> dict:
        with open(self.path, encoding="utf-8") as f:
            return json.load(f)

    def _save(self, data: dict):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def _get_user_data(self, user_id: int) -> list:
        data = self._load()
        return data.get(str(user_id), [])

    def _set_user_data(self, user_id: int, tasks: list):
        data = self._load()
        data[str(user_id)] = tasks
        self._save(data)

    def _next_id(self, tasks: list) -> int:
        return max((task["id"] for task in tasks), default=0) + 1

    def add(self, user_id: int, text: str):
        tasks = self._get_user_data(user_id)
        new_task = {
            "id": self._next_id(tasks),
            "text": text,
            "done": False,
            "created_at": datetime.now().isoformat(),
        }
        tasks.append(new_task)
        self._set_user_data(user_id, tasks)
        return new_task

    def list(self, user_id: int) -> list:
        return self._get_user_data(user_id)

    def mark_done(self, user_id: int, task_id: int) -> bool:
        tasks = self._get_user_data(user_id)
        found = False
        for task in tasks:
            if task["id"] == task_id:
                task["done"] = True
                found = True
                break
        if found:
            self._set_user_data(user_id, tasks)
        return found

    def count_users(self) -> int:
        data = self._load()
        return len(data.keys())

    def file_size_kb(self) -> float:
        if not os.path.exists(self.path):
            return 0
        return os.path.getsize(self.path) / 1024

    def add_user_if_not_exists(self, user_id: int):
        data = self._load()
        uid = str(user_id)
        if uid not in data:
            data[uid] = []
            self._save(data)
