from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.models.schemas import ChatRequest
from app.services.intent_service import detect_intent
from app.services.llm_service import generate_streaming_response
from app.services.memory_service import get_history, save_message

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/")
def chat(request: ChatRequest):

    history = get_history(request.user_id)

    intent = detect_intent(request.message)

    def response_generator():
        full_response = ""
        for chunk in generate_streaming_response(intent, request.message, history):
            full_response += chunk
            yield chunk
        
        # Save the full message to history after the stream finishes
        save_message(request.user_id, request.message, full_response)

    return StreamingResponse(response_generator(), media_type="text/plain")