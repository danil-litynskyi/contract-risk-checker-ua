import streamlit as st
from services.document_parser import extract_document_text
from services.legal_analyzer import analyze_contract
from services.report_generator import generate_analysis_report
import logging
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)


logging.basicConfig(
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


st.set_page_config(
    page_title="Contract Risk Checker UA",
    page_icon="⚖️",
    layout="wide",
)


st.markdown(
    """
    Analyze service agreements under Ukrainian law.

    Upload your contract to identify potential
    legal risks and receive preliminary recommendations.
    """
)

st.divider()

uploaded_file = st.file_uploader(
    "Upload your service agreement",
    type=["pdf", "docx"],
    accept_multiple_files=False,
)


if isinstance(uploaded_file, list):
    st.error("Please upload one file at a time.")

elif uploaded_file is not None:
    st.success(f"Successfully uploaded: {uploaded_file.name}")

    if st.button("Analyze contract", type="primary"):
        try:
            with st.spinner("Extracting document text..."):
                contract_text = extract_document_text(
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                )

            st.success("Document text extracted successfully!")

            with st.expander("View extracted document text"):
                st.text_area(
                    "Contract text",
                    value=contract_text,
                    height=300,
                )

            with st.spinner("Analyzing contract with AI..."):
                analysis = analyze_contract(contract_text)

            st.divider()
            st.header("Analysis results")


            if analysis.document_type == "other":
                st.warning(
                    "The uploaded document does not appear to be "
                    "a service agreement."
                )
                st.write(analysis.overall_assessment)

            else:
                st.subheader("Overall assessment")
                st.write(analysis.overall_assessment)

                st.subheader("Identified risks")

                if not analysis.risks:
                    st.success("No specific risks were identified.")

            for index, risk in enumerate(analysis.risks, start=1):
                with st.container(border=True):
                    st.markdown(f"### Risk #{index}")

                    if risk.risk_level == "high":
                        st.error("HIGH RISK")
                    elif risk.risk_level == "medium":
                        st.warning("MEDIUM RISK")
                    else:
                        st.success("LOW RISK")

                    st.markdown("**Contract clause:**")
                    st.write(risk.clause)

                    st.markdown("**Explanation:**")
                    st.write(risk.explanation)

                    st.markdown("**Recommendation:**")
                    st.write(risk.recommendation)

                    st.markdown("**Legal basis:**")

                    if risk.legal_basis:
                        for basis in risk.legal_basis:
                            st.markdown(
                                f"**{basis.act_name}, "
                                f"Article {basis.article}**"
                            )
                            st.write(basis.explanation)

                            st.caption(
                                f"Verification status: "
                                f"{basis.verification_status}"
                            )
                    else:
                        st.info(
                            "No relevant legal provision was identified."
                        )
            report_pdf = generate_analysis_report(
                document_name=uploaded_file.name,
                analysis=analysis,
            )

            st.download_button(
                label="Download Analysis Report",
                data=report_pdf,
                file_name="contract_analysis_report.pdf",
                mime="application/pdf",
            )

        except AuthenticationError:
            st.error("API authentication failed. Please contact support.")

        except RateLimitError:
            st.error(
                "The API usage limit or available quota has been reached. "
                "Please try again later."
            )

        except APITimeoutError:
            st.error("The AI service took too long to respond. Please try again.")

        except APIConnectionError:
            st.error("Unable to connect to the AI service. Please try again.")

        except APIStatusError:
            logging.exception("OpenAI API returned an unsuccessful status.")
            st.error("The AI service returned an error. Please try again later.")

        except ValueError as error:
            st.warning(str(error))

        except Exception:
            logging.exception("Unexpected contract analysis error.")
            st.error("An unexpected error occurred. Please try again later.")


st.divider()

st.caption(
    "Disclaimer: This tool provides preliminary AI-assisted "
    "information and does not constitute legal advice. "
    "All legal references require independent verification."
)
