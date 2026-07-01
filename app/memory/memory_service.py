from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.database.models import (
    ConversationSession,
    ConversationMessage,
)

from app.models.memory import (
    ConversationMemory,
    MemoryMessage,
)


class MemoryService:

    def __init__(self):
        pass

    def _get_db(self) -> Session:
        return SessionLocal()

    def create_session(self, session_id: str):

        db = self._get_db()

        session = (
            db.query(ConversationSession)
            .filter(
                ConversationSession.session_id == session_id
            )
            .first()
        )

        if session is None:
            session = ConversationSession(
                session_id=session_id
            )

            db.add(session)
            db.commit()

        db.close()

    def add_message(
        self,
        session_id: str,
        role: str,
        message_type: str,
        content: str,
    ):

        db = self._get_db()

        session = (
            db.query(ConversationSession)
            .filter(
                ConversationSession.session_id == session_id
            )
            .first()
        )

        if session is None:

            session = ConversationSession(
                session_id=session_id
            )

            db.add(session)
            db.commit()

        message = ConversationMessage(
            session_id=session_id,
            role=role,
            message_type=message_type,
            content=content,
        )

        db.add(message)

        db.commit()

        db.close()

    def load_messages(
        self,
        session_id: str,
    ) -> ConversationMemory:

        db = self._get_db()

        session = (
            db.query(ConversationSession)
            .filter(
                ConversationSession.session_id == session_id
            )
            .first()
        )

        if session is None:
            db.close()

            return ConversationMemory(
                session_id=session_id,
                messages=[]
            )

        messages = (
            db.query(ConversationMessage)
            .filter(
                ConversationMessage.session_id == session_id
            )
            .order_by(
                ConversationMessage.created_at.asc()
            )
            .all()
        )

        conversation = ConversationMemory(
            session_id=session_id,
            messages=[
                MemoryMessage(
                    role=message.role,
                    message_type=message.message_type,
                    content=message.content,
                )
                for message in messages
            ],
        )

        db.close()

        return conversation

    def save_conversation(self, context):

        self.create_session(
            context.session_id
        )

        self.add_message(
            session_id=context.session_id,
            role="user",
            message_type="request",
            content=context.request,
        )

        self.add_message(
            session_id=context.session_id,
            role="assistant",
            message_type="goal",
            content=context.goal,
        )

        self.add_message(
            session_id=context.session_id,
            role="assistant",
            message_type="document",
            content=context.final_document,
        )