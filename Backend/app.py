from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.audio_routes import router as audio_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(audio_router)

@app.get("/")
def root():
    return {"message": "AI Meeting Automation API Running"}