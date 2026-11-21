from io import BytesIO
from datetime import datetime
from pathlib import Path
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    KeepTogether,
)


BASE_DIR = Path(__file__).resolve().parent.parent
FONT_PATH = BASE_DIR / "fonts" / "DejaVuSans.ttf"

pdfmetrics.registerFont(
    TTFont("DejaVuSans", str(FONT_PATH))
)


def generate_analysis_report(
    document_name: str,
    analysis,
) -> bytes:
    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=20 * mm,
        bottomMargin=20 * mm,
        title="Contract Risk Analysis Report",
        author="Contract Risk Checker UA",
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="UkrainianTitle",
        parent=styles["Title"],
        fontName="DejaVuSans",
        fontSize=18,
        alignment=TA_CENTER,
        spaceAfter=12,
    ))

    styles.add(ParagraphStyle(
        name="UkrainianBody",
        parent=styles["BodyText"],
        fontName="DejaVuSans",
        fontSize=10,
        leading=15,
        spaceAfter=6,
    ))

    styles.add(ParagraphStyle(
        name="UkrainianHeading",
        parent=styles["Heading2"],
        fontName="DejaVuSans",
        fontSize=13,
        spaceBefore=12,
        spaceAfter=6,
    ))

    story = []

    def add_paragraph(text: str, style="UkrainianBody"):
        safe_text = (
            str(text)
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace("\n", "<br/>")
        )
        story.append(Paragraph(safe_text, styles[style]))

    add_paragraph("CONTRACT RISK ANALYSIS REPORT", "UkrainianTitle")

    add_paragraph(f"Document: {document_name}")
    add_paragraph(
        f"Analysis date: {datetime.now().strftime('%d.%m.%Y %H:%M')}"
    )

    story.append(Spacer(1, 8))

    add_paragraph("Overall assessment", "UkrainianHeading")
    add_paragraph(analysis.overall_assessment)

    add_paragraph("Identified risks", "UkrainianHeading")

    if not analysis.risks:
        add_paragraph("No specific risks were identified.")
    else:
        for index, risk in enumerate(analysis.risks, start=1):
            risk_content = []

            risk_content.append(
                Paragraph(
                    f"Risk #{index} — {risk.risk_level.upper()}",
                    styles["UkrainianHeading"],
                )
            )

            def add_risk_field(label: str, value: str):
                safe_value = (
                    str(value)
                    .replace("&", "&amp;")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;")
                    .replace("\n", "<br/>")
                )
                risk_content.append(
                    Paragraph(
                        f"<b>{label}</b> {safe_value}",
                        styles["UkrainianBody"],
                    )
                )

            add_risk_field("Contract clause:", risk.clause)
            add_risk_field("Explanation:", risk.explanation)
            add_risk_field("Recommendation:", risk.recommendation)

            if risk.legal_basis:
                risk_content.append(
                    Paragraph(
                        "<b>Legal basis:</b>",
                        styles["UkrainianBody"],
                    )
                )

                for basis in risk.legal_basis:
                    add_risk_field(
                        f"{basis.act_name}, Article {basis.article}:",
                        basis.explanation,
                    )
                    add_risk_field(
                        "Applicability:",
                        basis.applicability,
                    )
                    add_risk_field(
                        "Verification status:",
                        basis.verification_status,
                    )
            else:
                risk_content.append(
                    Paragraph(
                        "<b>Legal basis:</b> No sufficiently "
                        "relevant provision was identified "
                        "in the available legal database.",
                        styles["UkrainianBody"],
                    )
                )

            story.append(KeepTogether(risk_content))
            story.append(Spacer(1, 8))

    story.append(Spacer(1, 12))

    add_paragraph(
        "Disclaimer: This report contains preliminary AI-assisted "
        "information and does not constitute legal advice. Legal "
        "references and conclusions must be independently verified."
    )

    pdf.build(story)

    return buffer.getvalue()
