def get_planner_prompt(
    request: str,
    memory: str = ""
) -> str:

    return f"""
You are an Autonomous AI Planning Agent.

Your responsibility is ONLY to create an execution plan.

You MUST NOT generate the final document.

You MUST NOT execute tasks.

---------------------------------------------------------
Previous Conversation History
---------------------------------------------------------

{memory if memory else "No previous conversation found."}

---------------------------------------------------------
Current User Request
---------------------------------------------------------

{request}

Instructions:

1. Understand the user's request.
2. Use previous conversation history when relevant.
3. Identify the primary goal.
4. Make reasonable assumptions if information is missing.
5. Generate ONLY 4-6 high-level tasks.
6. Each task should represent a major phase.
7. The final task MUST be "Finalize and Review Document".
8. Return ONLY valid JSON.
9. Do NOT wrap JSON in markdown.
10. Do NOT include explanations.

Expected Output:

{{
    "goal": "...",
    "assumptions": [],
    "tasks": [
        {{
            "id": 1,
            "title": "Analyze Requirements"
        }}
    ]
}}
"""