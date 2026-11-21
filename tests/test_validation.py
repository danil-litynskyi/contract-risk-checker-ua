import pytest
from pydantic import ValidationError

from services.legal_analyzer import (
    ContractAnalysis,
    ContractRisk,
    LegalBasis,
)


def test_valid_contract_risk():
    risk = ContractRisk(
        risk_level="high",
        clause="The Contractor may change the price.",
        legal_basis=[],
        explanation="The clause creates uncertainty.",
        recommendation="Define a clear price adjustment mechanism.",
    )

    assert risk.risk_level == "high"


def test_invalid_risk_level():
    with pytest.raises(ValidationError):
        ContractRisk(
            risk_level="critical",
            clause="Example clause",
            legal_basis=[],
            explanation="Example explanation",
            recommendation="Example recommendation",
        )


def test_empty_legal_basis_is_allowed():
    risk = ContractRisk(
        risk_level="medium",
        clause="Example clause",
        legal_basis=[],
        explanation="Example explanation",
        recommendation="Example recommendation",
    )

    assert risk.legal_basis == []


def test_contract_analysis_structure():
    analysis = ContractAnalysis(
        document_type="service_agreement",
        overall_assessment="The contract contains risks.",
        risks=[],
    )

    assert analysis.document_type == "service_agreement"
    assert analysis.overall_assessment == "The contract contains risks."
    assert analysis.risks == []


def test_legal_basis_verification_status():
    with pytest.raises(ValidationError):
        LegalBasis(
            act_name="Civil Code of Ukraine",
            article="632",
            explanation="Relevant provision.",
            applicability="direct",
            verification_status="verified",
        )


def test_other_document_type_is_allowed():
    analysis = ContractAnalysis(
        document_type="other",
        overall_assessment="This is an educational article.",
        risks=[],
    )

    assert analysis.document_type == "other"
    assert analysis.risks == []


def test_invalid_document_type():
    with pytest.raises(ValidationError):
        ContractAnalysis(
            document_type="invoice",
            overall_assessment="This is an invoice.",
            risks=[],
        )
