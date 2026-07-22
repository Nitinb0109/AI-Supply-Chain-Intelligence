from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from backend.services.intelligence_engine import IntelligenceEngine
from backend.llm import ask_llm


# -------------------------------------------------
# FastAPI App
# -------------------------------------------------

app = FastAPI(
    title="Economic Supply Chain Intelligence API",
    description="AI-powered Supply Chain Risk Analysis using GraphRAG + Gemini",
    version="2.0.0"
)

# -------------------------------------------------
# CORS
# -------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------
# Application state
# -------------------------------------------------

app.state.engine = None


def _list_names(items, limit=4):
    names = []
    for item in items[:limit]:
        name = item.get("name")
        if name:
            names.append(name)
    return ", ".join(names) if names else "the main affected supply chain nodes"


def _build_chat_fallback(question: str, context: dict) -> str:
    event = context.get("event", {}) or {}
    risk = context.get("risk", {}) or {}
    affected_nodes = context.get("affected_nodes", []) or []
    recommendations = context.get("recommendations", []) or []

    summary = event.get(
        "summary",
        "The current incident is affecting the energy supply chain."
    )
    route = event.get("route") or "key shipping routes"
    commodity = event.get("commodity") or "energy supplies"
    severity = event.get("severity") or "Unknown"
    risk_score = risk.get("risk_score", "N/A")
    risk_level = risk.get("risk_level", "Unknown")
    node_names = _list_names(affected_nodes)

    answer_parts = [
        f"Summary: {summary}",
        (
            f"This incident mainly affects {commodity} flows through {route} "
            f"and is currently rated {severity} severity."
        ),
        (
            f"The live risk score is {risk_score} with a {risk_level} risk level."
        ),
        f"Key affected nodes include {node_names}.",
    ]

    lowered_question = question.lower()
    if "recommend" in lowered_question or "what should" in lowered_question:
        if recommendations:
            answer_parts.append(
                "Recommended actions: " + " ".join(recommendations[:3])
            )
    elif recommendations:
        answer_parts.append(
            "Immediate action: " + recommendations[0]
        )

    return "\n\n".join(answer_parts)


@app.on_event("startup")
def startup_event():
    app.state.engine = IntelligenceEngine()

# -------------------------------------------------
# Request Models
# -------------------------------------------------

class NewsRequest(BaseModel):
    title: str
    description: str


class ChatRequest(BaseModel):
    question: str
    context: dict


# -------------------------------------------------
# Home
# -------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Economic Supply Chain Intelligence API",
        "llm": "Gemini 2.0 Flash",
        "status": "Running"
    }


# -------------------------------------------------
# Health
# -------------------------------------------------

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# -------------------------------------------------
# Analyze News
# -------------------------------------------------

@app.post("/analyze-news")
def analyze_news(news: NewsRequest, request: Request):

    try:

        article = {
            "title": news.title,
            "description": news.description
        }

        engine = request.app.state.engine

        if engine is None:
            engine = IntelligenceEngine()
            request.app.state.engine = engine

        result = engine.analyze_news(article)

        return result

    except Exception as e:

        import traceback
        traceback.print_exc()

        return {
            "status": "error",
            "message": str(e)
        }


# -------------------------------------------------
# AI Chat
# -------------------------------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    prompt = f"""
You are an AI Supply Chain Risk Analyst.

Current Analysis

{request.context}

User Question

{request.question}

Instructions:

- Answer using the available analysis.
- Explain clearly.
- Be concise.
- Mention affected suppliers, ports, routes and refineries when relevant.
- Give practical business suggestions.
"""

    try:

        answer = ask_llm(prompt)

        return {
            "status": "success",
            "answer": answer
        }

    except Exception as e:

        import traceback
        traceback.print_exc()

        return {
            "status": "fallback",
            "answer": _build_chat_fallback(request.question, request.context)
        }
