from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from core.ollama import call_ollama

from core.prompt import (
    build_first_message_prompt,
    build_lead_ai_prompt,
    build_fit_prompt
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- REQUEST ----------------

class ConversationItem(BaseModel):
    role: str
    content: str


class LeadAIRequest(BaseModel):
    lead_name: str
    destination: str
    travel_intent: str

    group_type: str = ""
    preferred_month: str = ""

    lead_message: str = ""

    conversation_history: List[ConversationItem] = []


# ---------------- AI CHAT ----------------

@app.post("/api/lead-ai")
def generate_ai_reply(data: LeadAIRequest):

    payload = data.dict()

    if payload["lead_message"] == "Generate first WhatsApp message":
        prompt = build_first_message_prompt(payload)
    else:
        prompt = build_lead_ai_prompt(payload)

    response = call_ollama(prompt)

    return {
        "success": True,
        "ai_reply": response
    }

# ---------------- FIT ANALYSIS ----------------

@app.post("/api/fit-analysis")
def fit_analysis(data: LeadAIRequest):

    prompt = build_fit_prompt(
        data.dict()
    )

    response = call_ollama(prompt)

    return {
        "success": True,
        "analysis": response
    }


# ---------------- HEALTH ----------------

@app.get("/")
def health():
    return {
        "status": "Nomichi AI running 🚀"
    }