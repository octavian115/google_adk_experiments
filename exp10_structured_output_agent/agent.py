import os
import re
from typing import Literal

from dotenv import load_dotenv

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from pydantic import BaseModel, ConfigDict, Field, field_validator

load_dotenv()

# Same Sarvam setup as exp08 and exp09 (OpenAI-compatible endpoint through LiteLlm).
sarvam_model = LiteLlm(
    model="openai/deepseekv4.1-flash-1017",
    api_base="https://api.sarvam.ai/v2",
    api_key=os.environ["SARVAM_API_KEY"],
)

# "Other" = they named a course we don't offer. null = they named no course.
Course = Literal["Gen AI", "Data Science", "MLOps", "Deep Learning", "Other"]

EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s.]+(\.[^@\s.]+)+")


class Enquiry(BaseModel):
    """A course enquiry, extracted from a student's message."""

    # Trim spaces around text, and reject any field that isn't listed here.
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    # No field has a default, so the model must always return all four keys.
    # "| None" lets it say null instead of inventing a missing value.
    name: str | None = Field(
        min_length=1,
        max_length=100,
        description=(
            "The student's own name as they wrote it, without titles or greetings. "
            "Example: 'Hi, I'm Dr. Priya Sharma' -> 'Priya Sharma'. "
            "Do not guess the name from the email address. Use null if it is not given."
        ),
    )
    email: str | None = Field(
        max_length=254,
        description=(
            "The student's email address. "
            "Convert spoken forms: 'priya at gmail dot com' -> 'priya@gmail.com'. "
            "Do not complete or correct a partial address. "
            "Use null if it is missing or incomplete, such as 'priya@gmail'."
        ),
    )
    interested_in: Course | None = Field(
        description=(
            "The course the student wants. Map synonyms to the closest option: "
            "'generative AI', 'LLMs', 'AI agents' or 'Google ADK' -> 'Gen AI'; "
            "'data analysis' -> 'Data Science'; "
            "'model deployment' -> 'MLOps'; 'neural networks' -> 'Deep Learning'. "
            "If they name several, use the one they want most, or else the first. "
            "Use 'Other' if they name a course that fits none of these. "
            "Use null if they name no course."
        ),
    )
    budget_inr: int | None = Field(
        gt=0,
        lt=50_000,
        description=(
            "The student's total budget in Indian rupees, as a plain whole number "
            "with no commas, symbols or units. 'K' means thousand: "
            "'15K', '15k', 'Rs 15,000' and '15 hazaar' all mean 15000. "
            "'1 lakh' means 100000. If no currency is named, assume rupees. "
            "For a range such as '10-15K', use the upper limit, 15000. "
            "Must be more than 0 and less than 50000. "
            "If the amount is outside those limits, use null; never change it to fit. "
            "Also use null if no budget is given, it is in another currency, "
            "or it is only a monthly amount."
        ),
    )

    @field_validator("name")
    @classmethod
    def tidy_name(cls, value: str | None) -> str | None:
        """Turn 'Priya   Sharma' into 'Priya Sharma'."""
        return " ".join(value.split()) if value else value

    @field_validator("email")
    @classmethod
    def check_email(cls, value: str | None) -> str | None:
        """Reject malformed emails and store the rest in lowercase."""
        if value is None:
            return None
        if not EMAIL_PATTERN.fullmatch(value):
            raise ValueError("not a valid email address")
        return value.lower()


root_agent = Agent(
    model=sarvam_model,  # was: model='gemini-3.5-flash'
    name='root_agent',
    description="Extract student inquiry details from message.",
    instruction=(
        "Read the student message and extract their details. "
        "Follow each field's description. Use only what the student said, "
        "and use null for anything missing. Never invent a value. "
        "If the message is a question, do not answer it; still extract the details."
    ),
    tools=[],
    output_schema=Enquiry,
    # ADK only runs the checks above when output_key is set. The checked result is
    # saved in session state, without null fields: read it with enquiry.get("email").
    output_key="enquiry",
)
