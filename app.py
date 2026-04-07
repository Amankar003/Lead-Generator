import streamlit as st
from backend import process_leads, generate_emails, export_files

st.set_page_config(layout="wide")
st.title("🚀 AI Lead Generator")

link = st.text_input("Paste Google Maps Link")

if "df" not in st.session_state:
    st.session_state.df = None

if st.button("Generate Leads"):
    with st.spinner("Fetching leads..."):
        df = process_leads(link)

        if df is not None and not df.empty:
            st.session_state.df = df
            st.success(f"{len(df)} Leads Generated ✅")
        else:
            st.error("No data found ❌")

if st.session_state.df is not None:
    st.dataframe(st.session_state.df)

    if st.button("Download Leads"):
        with st.spinner("Generating files..."):
            df = generate_emails(st.session_state.df)
            zip_path = export_files(df)

            st.success("Leads ready for download ✅")

            with open(zip_path, "rb") as f:
                st.download_button(
                    "Download Leads (ZIP)",
                    f,
                    file_name="leads.zip"
                )