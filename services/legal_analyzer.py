from typing import Literal
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field
import json
from legal.legislation import LEGISLATION

load_dotenv()

client = OpenAI()


class LegalBasis(BaseModel):
    act_name: str = Field(
        description="Full name of the Ukrainian legal act."
    )
    article: str = Field(
        description="Specific article or provision."
    )
    explanation: str = Field(
        description="Why this legal provision is relevant."
    )
    verification_status: Literal[
        "not_verified",
        "not_found"
    ]


class ContractRisk(BaseModel):
    risk_level: Literal["low", "medium", "high"]
    clause: str = Field(
        description="Exact excerpt from the contract."
    )
    legal_basis: list[LegalBasis]
    explanation: str
    recommendation: str


class ContractAnalysis(BaseModel):
    overall_assessment: str
    risks: list[ContractRisk]


def get_legal_context() -> str:
    return json.dumps(
        LEGISLATION,
        ensure_ascii=False,
        indent=2,
    )


def analyze_contract(contract_text: str) -> ContractAnalysis:
    legal_context = get_legal_context()

    response = client.responses.parse(
        model="gpt-5.4-mini",
        instructions=(
            "You are a legal analysis assistant specializing in Ukrainian law. "
            "Analyze the provided contract using ONLY the legal provisions "
            "provided in the legal database. "
            "Never invent legal provisions, article numbers or court decisions. "
            "If no provided provision is relevant, return an empty legal_basis. "
            "For every legal reference, use its exact article number and act name "
            "from the database. "
            "All legal references must have verification_status='not_verified'. "
            "Quote exact clauses from the contract. "
            "Distinguish legal risks from drafting recommendations. "
            "Do not claim that a contract is invalid merely because a clause "
            "is incomplete or potentially unfavorable."
        ),
        input=(
            f"LEGAL DATABASE:\n{legal_context}\n\n"
            f"CONTRACT TEXT:\n{contract_text}"
        ),
        text_format=ContractAnalysis,
    )

    if response.output_parsed is None:
        raise ValueError("The model did not return a structured analysis.")

    return response.output_parsed
