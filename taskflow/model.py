from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class Task:
    id: int
    title: str
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    done_at: Optional[str] = None

    def is_done(self) -> bool:
        return self.done_at is not None

