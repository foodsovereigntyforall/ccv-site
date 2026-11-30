from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# 1. Initialize the FastAPI app
app = FastAPI(title="Cultivating Community Backend")

# 2. Enable CORS so your GitHub Pages front-end can fetch data from this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows your local frontend to hit this backend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Define the incoming data structure
class ChatRequest(BaseModel):
    message: str

# 4. Chat endpoint (no AI model is connected)
@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    raise HTTPException(status_code=501, detail="No AI model is connected.")

if __name__ == "__main__":
    import uvicorn
    # Runs the server on localhost:8000
    uvicorn.run(app, host="0.0.0.0", port=8000)
