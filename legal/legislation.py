from datetime import date


SOURCE_URL = "https://zakon.rada.gov.ua/laws/show/435-15"

LAST_UPDATED = date(2026, 11, 20)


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
    "623": {
        "act": "Civil Code of Ukraine",
        "article": "623",
        "title": "Damages caused by breach of an obligation",
        "rule_summary": (
            "A debtor who breaches an obligation must compensate "
            "the creditor for the resulting damages. The creditor "
            "must prove the amount of damages. The article also "
            "addresses the assessment of actual losses and lost profits."
        ),
        "relevance": [
            "damages",
            "compensation for losses",
            "lost profits",
            "liability for breach",
            "відшкодування збитків",
            "упущена вигода",
            "компенсація шкоди",
        ],
    },
    "651": {
        "act": "Civil Code of Ukraine",
        "article": "651",
        "title": "Grounds for amendment or termination of a contract",
        "rule_summary": (
            "A contract may be amended or terminated by agreement "
            "of the parties, unless otherwise provided by the contract "
            "or law. Judicial termination may be available in cases "
            "of material breach or other legally established grounds. "
            "Unilateral refusal is possible where such a right is "
            "provided by the contract or law."
        ),
        "relevance": [
            "contract termination",
            "unilateral termination",
            "amendment of a contract",
            "termination procedure",
            "розірвання договору",
            "одностороння відмова",
            "зміна договору",
            "припинення договору",
        ],
    },
    "907": {
        "act": "Civil Code of Ukraine",
        "article": "907",
        "title": "Termination of a service agreement",
         "rule_summary": (
             "A service agreement may be terminated, including through "
             "unilateral refusal, on the grounds and according to the "
             "procedure established by the Civil Code, other laws, "
             "or the parties' agreement. The procedure and consequences "
             "of termination are determined by the parties' agreement "
             "or by law."
         ),
        "relevance": [
            "termination of a service agreement",
            "unilateral refusal of services",
            "service agreement termination procedure",
            "розірвання договору про надання послуг",
            "одностороння відмова від договору",
            "припинення договору про послуги",
        ],
    },
    "614": {
        "act": "Civil Code of Ukraine",
        "article": "614",
        "title": "Fault as a ground of liability for breach of obligation",
        "rule_summary": (
            "A person is liable for a breach of an obligation "
            "if the breach occurred through that person's fault, "
            "unless otherwise established by the contract or law. "
            "A transaction that cancels or limits liability for "
            "intentional breach of an obligation is void."
        ),
        "relevance": [
            "exclusion of liability",
            "limitation of liability",
            "intentional breach",
            "fault",
            "contractual liability",
        ],
    },
}


LEGAL_CATEGORIES = {
    "termination": ["651", "907"],
    "damages": ["614", "623", "906"],
    "pricing": ["632", "903"],
    "performance": ["610", "611", "901"],
    "service_scope": ["638", "901"],
}


def get_relevant_articles(category: str) -> list[str]:
    return LEGAL_CATEGORIES.get(category, [])


def search_legal_provisions(keyword: str) -> list[dict]:
    results = []

    for provision in LEGISLATION.values():
        searchable_text = " ".join(
            provision["relevance"]
        ).lower()

        if keyword.lower() in searchable_text:
            results.append(provision)

    return results


def get_relevant_provisions(category: str) -> list[dict]:
    article_numbers = get_relevant_articles(category)

    return [
        LEGISLATION[number]
        for number in article_numbers
        if number in LEGISLATION
    ]


def get_provisions_for_categories(
    categories: list[str],
) -> list[dict]:
    provisions = {}

    for category in categories:
        for provision in get_relevant_provisions(category):
            article_number = provision["article"]
            provisions[article_number] = provision

    return list(provisions.values())

print(get_provisions_for_categories(["service_scope", "performance"]))
