import json
import os
from pathlib import Path
from typing import Iterable, List, Optional

from .model import Task


DEFAULT_HOME = Path(os.path.expanduser("~/.taskflow"))
DEFAULT_HOME.mkdir(parents=True, exist_ok=True)
DATA_FILE = DEFAULT_HOME / "tasks.jsonl"


def _read_lines() -> List[str]:
    if not DATA_FILE.exists():
        return []
    return DATA_FILE.read_text().splitlines()


def _write_lines(lines: Iterable[str]) -> None:
    DATA_FILE.write_text("\n".join(lines) + ("\n" if lines else ""))


def list_tasks() -> List[Task]:
    out: List[Task] = []
    for line in _read_lines():
        if not line.strip():
            continue
        obj = json.loads(line)
        # Normalize potential older records missing fields
        obj.setdefault("tags", [])
        out.append(Task(**obj))
    return out


def _next_id(tasks: List[Task]) -> int:
    return (max((t.id for t in tasks), default=0) + 1)


def add_task(title: str, tags: Optional[List[str]] = None) -> Task:
    tasks = list_tasks()
    task = Task(id=_next_id(tasks), title=title, tags=tags or [])
    with DATA_FILE.open("a") as f:
        f.write(json.dumps(task.__dict__) + "\n")
    return task


def mark_done(task_id: int) -> Optional[Task]:
    tasks = list_tasks()
    target = None
    for t in tasks:
        if t.id == task_id:
            t.done_at = t.done_at or Task(id=0, title="").created_at
            target = t
            break
    if target is None:
        return None
    _write_lines(json.dumps(t.__dict__) for t in tasks)
    return target
