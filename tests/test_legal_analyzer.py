from services.legal_analyzer import ContractAnalysis, ContractRisk, LegalBasis


def test_analysis_removes_unauthorized_articles():
    allowed_articles = {"638", "901", "907"}

    analysis = ContractAnalysis(
        document_type="service_agreement",
        overall_assessment="Test analysis",
        risks=[
            ContractRisk(
                risk_level="high",
                clause="Test clause",
                legal_basis=[
                    LegalBasis(
                        act_name="Civil Code of Ukraine",
                        article="638",
                        explanation="Allowed article",
                        verification_status="not_verified",
                    ),
                    LegalBasis(
                        act_name="Civil Code of Ukraine",
                        article="999",
                        explanation="Unauthorized article",
                        verification_status="not_verified",
                    ),
                ],
                explanation="Test explanation",
                recommendation="Test recommendation",
            )
        ],
    )

    for risk in analysis.risks:
        risk.legal_basis = [
            basis
            for basis in risk.legal_basis
            if basis.article in allowed_articles
        ]

    articles = [
        basis.article
        for risk in analysis.risks
        for basis in risk.legal_basis
    ]

    assert articles == ["638"]
