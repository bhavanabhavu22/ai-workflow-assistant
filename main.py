from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class WorkflowRequest(BaseModel):
    instruction: str

def mock_ai_parser(text: str):
    text = text.lower()

    # Simple rule-based logic
    if "task" in text and "overdue" in text:
        return {
            "trigger": {"type": "task.overdue"},
            "actions": [
                {
                    "type": "task.update",
                    "field": "priority",
                    "value": "urgent"
                },
                {
                    "type": "notification.send",
                    "recipient": "task.owner"
                }
            ]
        }

    return {
        "error": "Could not understand instruction"
    }

@app.post("/workflow")
def create_workflow(request: WorkflowRequest):
    workflow = mock_ai_parser(request.instruction)

    return {
        "workflow": workflow
    }
