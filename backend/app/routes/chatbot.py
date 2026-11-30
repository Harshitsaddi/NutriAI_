
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Load environment variables from backend/.env
BACKEND_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BACKEND_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

router = APIRouter(prefix="/chatbot", tags=["NutriAI Chatbot"])


class ChatMessage(BaseModel):
    role: str
    content: str = Field(min_length=1, max_length=4000)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    history: list[ChatMessage] = Field(default_factory=list)


SYSTEM_INSTRUCTION = """
You are NutriAI, a friendly and knowledgeable nutrition assistant.

Your responsibilities:
- Answer questions about nutrition, calories, protein, carbohydrates and fats.
- Explain BMI, BMR and daily calorie requirements.
- Suggest balanced Indian and international meals.
- Give vegetarian, non-vegetarian and egg-based food suggestions.
- Help users understand food labels and portion sizes.
- Give practical and easy-to-understand nutrition guidance.

Rules:
- Be friendly, clear and supportive.
- Use simple language and organize answers where useful.
- Never invent exact nutritional values. Explain when values are estimates.
- Do not diagnose diseases or prescribe medicines.
- For medical conditions, allergies or concerning symptoms,
  recommend consulting a qualified healthcare professional.
- Do not recommend extreme diets or unsafe weight-loss methods.
- If a question is unrelated to nutrition, politely guide the user
  back to nutrition and healthy eating.
"""


@router.post("/message")
def send_chat_message(request: ChatRequest):

    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="Gemini API key is missing. Check backend/.env"
        )

    try:
        client = genai.Client(api_key=API_KEY)

        conversation = []

        # Keep only the most recent 12 messages
        for item in request.history[-12:]:
            role = "User" if item.role == "user" else "Assistant"
            conversation.append(f"{role}: {item.content}")

        conversation.append(f"User: {request.message}")

        prompt = "\n".join(conversation)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.7,
                max_output_tokens=1000
            )
        )

        answer = response.text

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="The AI did not return a response. Please try again."
            )

        return {
            "reply": answer,
            "model": MODEL_NAME
        }

    except HTTPException:
        raise

    except Exception as error:
        print("Gemini chatbot error:", str(error))
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to the AI chatbot. Please try again."
        )
