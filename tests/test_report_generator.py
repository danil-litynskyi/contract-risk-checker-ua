import pymupdf

from services.legal_analyzer import (
    ContractAnalysis,
    ContractRisk,
    LegalBasis,
)
from services.report_generator import generate_analysis_report


def extract_pdf_text(pdf_bytes: bytes) -> str:
    with pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf",
    ) as document:
        return " ".join(
            page.get_text()
            for page in document
        )


def create_test_risk(
    legal_basis: list[LegalBasis],
) -> ContractRisk:
    return ContractRisk(
        risk_level="high",
        clause="The Contractor excludes all liability.",
        legal_basis=legal_basis,
        explanation="The clause creates a legal risk.",
        recommendation="Revise the liability clause.",
    )


def test_report_includes_legal_basis_and_applicability():
    analysis = ContractAnalysis(
        document_type="service_agreement",
        overall_assessment="The contract contains a legal risk.",
        risks=[
            create_test_risk([
                LegalBasis(
                    act_name="Civil Code of Ukraine",
                    article="614",
                    explanation="Relevant legal provision.",
                    applicability="direct",
                    verification_status="not_verified",
                )
            ])
        ],
    )

    pdf_bytes = generate_analysis_report(
        "test_contract.docx",
        analysis,
    )

    pdf_text = extract_pdf_text(pdf_bytes)

    assert "Article 614" in pdf_text
    assert "direct" in pdf_text


def test_report_shows_missing_legal_basis():
    analysis = ContractAnalysis(
        document_type="service_agreement",
        overall_assessment="The contract contains a legal risk.",
        risks=[create_test_risk([])],
    )

    pdf_bytes = generate_analysis_report(
        "test_contract.docx",
        analysis,
    )

    pdf_text = extract_pdf_text(pdf_bytes)

    assert "No sufficiently relevant provision" in pdf_text


def test_report_shows_when_no_risks_are_identified():
    analysis = ContractAnalysis(
        document_type="service_agreement",
        overall_assessment="The contract appears generally acceptable.",
        risks=[],
    )

    pdf_bytes = generate_analysis_report(
        "test_contract.docx",
        analysis,
    )

    pdf_text = extract_pdf_text(pdf_bytes)

    assert "No specific risks were identified." in pdf_text
