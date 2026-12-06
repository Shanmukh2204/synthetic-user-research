import os
from google import genai
from pydantic import BaseModel

class Persona(BaseModel):
    name: str
    role: str
    age: int
    pain_point: str
    skepticism: str

class PersonaBatch(BaseModel):
    personas: list[Persona]

def get_client() -> genai.Client:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Set GEMINI_API_KEY in your environment or secrets.")
    return genai.Client(api_key=api_key)

def generate_personas(segment: str, count: int = 5) -> list[Persona]:
    client = get_client()
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=(
            f"Generate {count} realistic, distinct synthetic user personas for segment: {segment}. "
            "Include realistic skepticism or reasons they might hesitate to adopt a new product."
        ),
        config={
            "response_mime_type": "application/json",
            "response_schema": PersonaBatch,
        },
    )
    return PersonaBatch.model_validate_json(response.text).personas

def simulate_reaction(persona: Persona, prompt_text: str) -> str:
    client = get_client()
    system_instruction = (
        f"You are {persona.name}, a {persona.age}-year-old {persona.role}. "
        f"Your main pain point is: {persona.pain_point}. "
        f"Your skepticism/hesitation is: {persona.skepticism}. "
        "Answer candidly in character. Do not sound like an AI assistant."
    )
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt_text,
        config={"system_instruction": system_instruction},
    )
    return response.text or ""
