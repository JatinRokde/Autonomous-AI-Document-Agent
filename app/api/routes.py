from fastapi import APIRouter

from app.agent.controller import AgentController
from app.models.request import AgentRequest

router = APIRouter()

controller = AgentController()


@router.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "Fluid AI Autonomous Agent"
    }


@router.post("/agent")
def run_agent(request: AgentRequest):
    return controller.run(request)