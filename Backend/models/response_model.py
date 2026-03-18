from pydantic import BaseModel
from typing import List


class ActionItem(BaseModel):
    task: str
    owner: str
    deadline: str


class ResponseModel(BaseModel):
    transcript: str
    summary: str
    action_items: List[ActionItem]
    decisions: List[str]