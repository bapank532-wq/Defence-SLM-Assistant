import streamlit as st, json
from src.pipeline import run
from src.pdf_utils import extract_pdf_text
st.set_page_config(page_title="Defence SLM Assistant",page_icon="📄",layout="wide")
st.title("Defence Procurement & Policy Document Assistant")
st.caption("Offline document-only prototype | Acronym expansion + source-grounded extractive summary")
st.warning("Use only public, non-sensitive documents. Do not upload classified, restricted, operational, weapons-related, or personal data.")
pdf=st.file_uploader("Upload public PDF",type=["pdf"])
txt=st.text_area("Or paste a public document passage",height=220)
if st.button("Analyse document",type="primary"):
    try:
        source=extract_pdf_text(pdf) if pdf else txt
        if not source.strip(): st.error("Upload a PDF or paste text.")
        else:
            result=run(source)
            if result.get("refused"): st.error(result["reason"])
            else:
                c1,c2=st.columns(2)
                with c1:
                    st.subheader("Acronym-expanded text"); st.write(result["expanded_text"])
                    st.subheader("Recognised terms"); st.json(result["known_terms"])
                    st.subheader("Unknown acronym candidates"); st.write(", ".join(result["unknown_candidates"]) or "None detected")
                with c2:
                    st.subheader("Summary (max 120 words)")
                    st.write(result["summary"])
                    st.metric("Word count",result["summary_word_count"])
                    st.info(result["summary_method"])
                st.download_button("Download JSON",json.dumps(result,indent=2),"analysis.json","application/json")
    except Exception as e: st.exception(e)
