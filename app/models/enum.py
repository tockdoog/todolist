from enum import Enum

class PriorityTask(str, Enum):
    high = "high"
    medium = "medium"
    low = "low"