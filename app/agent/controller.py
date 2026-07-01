from uuid import uuid4

from app.agent.execution_context import ExecutionContext
from app.agent.planner import Planner
from app.agent.executor import Executor
from app.agent.composer import DocumentComposer
from app.agent.reflector import Reflector

from app.memory.memory_service import MemoryService
from app.tools.docx_tool import DocxTool

from app.models.request import AgentRequest
from app.models.response import AgentResponse


class AgentController:

    def __init__(self):

        self.planner = Planner()
        self.executor = Executor()
        self.composer = DocumentComposer()
        self.reflector = Reflector()
        self.docx_tool = DocxTool()
        self.memory_service = MemoryService()

    def run(self, agent_request: AgentRequest):

        session_id = agent_request.session_id or str(uuid4())

        context = ExecutionContext(
            request=agent_request.request,
            session_id=session_id
        )

        # Load previous conversation history
        context.memory = self.memory_service.load_messages(session_id)

        # Planning
        context = self.planner.create_plan(context)

        # Execution
        context = self.executor.execute(context)

        # Compose Draft
        context = self.composer.compose(context)

        # Reflection
        context = self.reflector.review(context)

        # Generate DOCX
        context = self.docx_tool.execute(context)

        # Save current interaction
        self.memory_service.save_conversation(context)

        return AgentResponse(
            status="success",
            session_id=context.session_id,
            goal=context.goal,
            assumptions=context.assumptions,
            execution_plan=context.tasks,
            execution_trace=context.execution_trace,
            document_path=context.document_path,
            message="Execution completed successfully."
        )