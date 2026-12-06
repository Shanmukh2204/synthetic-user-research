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

def get_client() -> genai.Client | None:
    api_key = (os.environ.get("GEMINI_API_KEY") or "").strip()
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

def _demo_personas(segment: str, count: int) -> list[Persona]:
    templates = [
        Persona(
            name="Aarav Mehta",
            role=f"Practical {segment}",
            age=22,
            pain_point="Wastes hours customizing workflows manually and hates repetitive forms.",
            skepticism="Doubts whether a new tool will actually save time or just add another login.",
        ),
        Persona(
            name="Sneha Nair",
            role=f"Detail-Oriented {segment}",
            age=24,
            pain_point="Needs accuracy and control over final output before sharing or submitting.",
            skepticism="Worries AI-generated suggestions sound generic or miss domain nuances.",
        ),
        Persona(
            name="Rohan Kulkarni",
            role=f"Budget-Conscious {segment}",
            age=21,
            pain_point="Relies on free tools and avoids subscriptions unless value is immediate.",
            skepticism="Will abandon onboarding immediately if asked for payment or too much data upfront.",
        ),
        Persona(
            name="Divya Sharma",
            role=f"Time-Pressed {segment}",
            age=25,
            pain_point="Juggles multiple deadlines and switches between mobile and laptop constantly.",
            skepticism="Skeptical of tools with steep learning curves or cluttered interfaces.",
        ),
        Persona(
            name="Karthik Rao",
            role=f"Early-Adopter {segment}",
            age=23,
            pain_point="Always looks for automation edges but drops tools that feel unreliable.",
            skepticism="Needs clear proof that the output outperforms doing it manually.",
        ),
    ]
    return [templates[i % len(templates)] for i in range(count)]

def generate_personas(segment: str, count: int = 5) -> tuple[list[Persona], str | None]:
    client = get_client()
    if client is None:
        return _demo_personas(segment, count), "No GEMINI_API_KEY configured — showing Demo Mode personas."
    try:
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
        return PersonaBatch.model_validate_json(response.text).personas, None
    except Exception as exc:
        return _demo_personas(segment, count), f"API unavailable ({type(exc).__name__}) — showing Demo Mode personas."

def simulate_reaction(persona: Persona, prompt_text: str, demo_mode: bool = False) -> str:
    if demo_mode:
        return (
            f"As a {persona.role}, my biggest hurdle is that {persona.pain_point.lower()} "
            f"Regarding your question ('{prompt_text[:80]}...'), I would only stick with it if the first "
            f"2 minutes prove clear value—otherwise, {persona.skepticism.lower()}"
        )
    client = get_client()
    if client is None:
        return simulate_reaction(persona, prompt_text, demo_mode=True)
    try:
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
    except Exception:
        return simulate_reaction(persona, prompt_text, demo_mode=True)
