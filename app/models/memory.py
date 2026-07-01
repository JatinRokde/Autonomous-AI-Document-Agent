from pydantic import BaseModel
from typing import List


class MemoryMessage(BaseModel):
    role: str
    message_type: str
    content: str


class ConversationMemory(BaseModel):
    session_id: str
    messages: List[MemoryMessage] = []