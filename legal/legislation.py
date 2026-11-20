from datetime import date


SOURCE_URL = "https://zakon.rada.gov.ua/laws/show/435-15"

LAST_VERIFIED = date(2026, 11, 20)


LEGISLATION = {
    "638": {
        "act": "Civil Code of Ukraine",
        "article": "638",
        "title": "Conclusion of a contract",
        "rule_summary": (
            "A contract is concluded when the parties reach "
            "agreement on all essential terms in the required form."
        ),
        "relevance": [
            "unclear subject matter",
            "missing essential terms",
            "uncertain contractual obligations",
        ],
    },
    "632": {
        "act": "Civil Code of Ukraine",
        "article": "632",
        "title": "Price",
        "rule_summary": (
            "The price is established by agreement of the parties. "
            "A change in price after conclusion of a contract is "
            "permitted only in cases and on conditions established "
            "by the contract or law. Price changes after performance "
            "are not permitted."
        ),
        "relevance": [
            "unilateral price changes",
            "unclear pricing mechanism",
            "price adjustment",
        ],
    },
    "901": {
        "act": "Civil Code of Ukraine",
        "article": "901",
        "title": "Service agreement",
        "rule_summary": (
            "Under a service agreement, the provider undertakes "
            "to provide a service at the customer's request, "
            "and the customer undertakes to pay for it."
        ),
        "relevance": [
            "scope of services",
            "provider obligations",
            "customer obligations",
        ],
    },
    "903": {
        "act": "Civil Code of Ukraine",
        "article": "903",
        "title": "Payment for services",
        "rule_summary": (
            "The customer must pay for the service in the amount, "
            "within the period and according to the procedure "
            "established by the agreement."
        ),
        "relevance": [
            "payment terms",
            "payment deadlines",
            "unclear payment procedure",
        ],
    },
    "905": {
        "act": "Civil Code of Ukraine",
        "article": "905",
        "title": "Term of a service agreement",
        "rule_summary": (
            "The term of a service agreement is established "
            "by agreement of the parties, unless otherwise "
            "provided by law."
        ),
        "relevance": [
            "contract duration",
            "service period",
            "unclear term",
        ],
    },
    "906": {
        "act": "Civil Code of Ukraine",
        "article": "906",
        "title": "Provider's liability",
        "rule_summary": (
            "The provider's liability for breach of a service "
            "agreement is determined by the provisions of "
            "the Civil Code and the agreement."
        ),
        "relevance": [
            "provider liability",
            "poor performance",
            "breach of obligations",
        ],
    },
    "610": {
        "act": "Civil Code of Ukraine",
        "article": "610",
        "title": "Breach of an obligation",
        "rule_summary": (
            "A breach of an obligation means its non-performance "
            "or performance in violation of the conditions "
            "determining its content."
        ),
        "relevance": [
            "non-performance",
            "improper performance",
            "breach of contract",
        ],
    },
    "611": {
        "act": "Civil Code of Ukraine",
        "article": "611",
        "title": "Legal consequences of breach",
        "rule_summary": (
            "Legal consequences of a breach are established "
            "by the contract or law."
        ),
        "relevance": [
            "contractual liability",
            "penalties",
            "consequences of breach",
        ],
    },
}


def search_legal_provisions(keyword: str) -> list[dict]:
    results = []

    for provision in LEGISLATION.values():
        searchable_text = " ".join(
            provision["relevance"]
        ).lower()

        if keyword.lower() in searchable_text:
            results.append(provision)

    return results
