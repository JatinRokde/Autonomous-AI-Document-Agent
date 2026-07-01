import json
from pathlib import Path

from app.models.memory import ConversationMemory


class MemoryStore:

    def __init__(self):

        self.memory_dir = Path("memory")

        self.memory_dir.mkdir(exist_ok=True)

    def load(self, session_id):

        file = self.memory_dir / f"{session_id}.json"

        if not file.exists():
            return None

        with open(file, "r") as f:

            data = json.load(f)

        return ConversationMemory(**data)

    def save(self, context):

        memory = ConversationMemory(

            session_id=context.session_id,

            request=context.request,

            goal=context.goal,

            final_document=context.final_document
        )

        file = self.memory_dir / f"{context.session_id}.json"

        with open(file, "w") as f:

            json.dump(
                memory.model_dump(),
                f,
                indent=4
            )