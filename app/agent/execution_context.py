from dataclasses import dataclass, field

from app.models.memory import ConversationMemory
from app.models.planner import Task


@dataclass
class ExecutionContext:

    # User Input
    request: str
    session_id: str

    # Conversation Memory
    memory: ConversationMemory | None = None

    # Planner Output
    goal: str = ""
    assumptions: list[str] = field(default_factory=list)
    tasks: list[Task] = field(default_factory=list)

    # Execution Trace
    execution_trace: list[str] = field(default_factory=list)

    # Final Document
    final_document: str = ""

    # Generated File
    document_path: str = ""