from services.legal_analyzer import (
    ContractAnalysis,
    ContractRisk,
    LegalBasis,
    filter_legal_basis,
)


def create_test_analysis(articles: list[str]) -> ContractAnalysis:
    return ContractAnalysis(
        document_type="service_agreement",
        overall_assessment="Test analysis",
        risks=[
            ContractRisk(
                risk_level="high",
                clause="Test clause",
                legal_basis=[
                    LegalBasis(
                        act_name="Civil Code of Ukraine",
                        article=article,
                        explanation="Test explanation",
                        applicability="direct",
                        verification_status="not_verified",
                    )
                    for article in articles
                ],
                explanation="Test explanation",
                recommendation="Test recommendation",
            )
        ],
    )


def test_analysis_removes_unauthorized_articles():
    analysis = create_test_analysis(["638", "999"])
    allowed_articles = {"638", "901", "907"}

    result = filter_legal_basis(analysis, allowed_articles)

    articles = [
        basis.article
        for risk in result.risks
        for basis in risk.legal_basis
    ]

    assert articles == ["638"]


def test_analysis_preserves_articles_614_and_906():
    analysis = create_test_analysis(["614", "906"])
    allowed_articles = {"614", "906"}

    result = filter_legal_basis(analysis, allowed_articles)

    articles = [
        basis.article
        for risk in result.risks
        for basis in risk.legal_basis
    ]

    assert articles == ["614", "906"]


def test_analysis_removes_all_unauthorized_articles():
    analysis = create_test_analysis(["999"])

    result = filter_legal_basis(analysis, {"614"})

    assert result.risks[0].legal_basis == []


def test_filter_legal_basis_corrects_act_name():
    analysis = create_test_analysis(articles=["614"])
    analysis.risks[0].legal_basis[0].act_name = "Incorrect Act"

    result = filter_legal_basis(analysis, {"614"})

    assert result.risks[0].legal_basis[0].act_name == (
        "Civil Code of Ukraine"
    )
