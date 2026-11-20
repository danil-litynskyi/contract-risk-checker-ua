import streamlit as st
from services.document_parser import extract_document_text

st.set_page_config(
    page_title="Contract Risk Checker UA",
    page_icon="⚖️",
    layout="wide",
)


st.title("⚖️ Contract Risk Checker UA")

st.subheader(
    "AI-powered preliminary contract analysis"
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
    st.success(
        f"Successfully uploaded: {uploaded_file.name}"
    )

    if st.button("Extract document text"):
        try:
            text = extract_document_text(
                uploaded_file.name,
                uploaded_file.getvalue(),
            )

            st.success("Text extracted successfully!")

            st.text_area(
                "Extracted document text",
                value=text,
                height=300,
            )

            st.caption(
                f"Extracted characters: {len(text)}"
            )

        except Exception as error:
            st.error(
                f"Document processing failed: {error}"
            )
