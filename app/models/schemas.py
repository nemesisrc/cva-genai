from pydantic import BaseModel

class ChatRequest(BaseModel):
    user_id: str
    message: str

class ChatResponse(BaseModel):
    response: str

'''
example request --->

{
 "user_id": "123",
 "message": "hello"
}

'''