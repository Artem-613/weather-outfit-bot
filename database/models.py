from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    user_id: int
    city: Optional[str] = None
    gender: Optional[str] = None          # male / female
    style: Optional[str] = None           # formal / casual / fun / practical
    morning_notify: bool = False
    notify_time: str = "07:00"