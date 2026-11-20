from services.legal_analyzer import PreliminaryClassification


def test_classification_structure():
    result = PreliminaryClassification(
        document_type="service_agreement",
        categories=["pricing", "termination"],
    )

    assert result.document_type == "service_agreement"
    assert "pricing" in result.categories
    assert "termination" in result.categories


def test_other_document_has_no_categories():
    result = PreliminaryClassification(
        document_type="other",
        categories=[],
    )

    assert result.categories == []
