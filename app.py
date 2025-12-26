import streamlit as st
from main import run_pipeline   # we’ll add this function
import json
import time

st.set_page_config(page_title="Module Extraction Agent", layout="wide")

st.title("📘 Module Extraction Agent")
st.write("Extract modules & submodules from documentation URLs")

#  Input 
urls_input = st.text_area(
    "Enter documentation URLs (one per line)",
    placeholder="https://www.chargebee.com/docs/2.0/")

run_button = st.button("Run Extraction")

# Cache results (Bonus Point) 
@st.cache_data(show_spinner=False)
def cached_run(urls):
    return run_pipeline(urls)

if run_button:
    urls = [u.strip() for u in urls_input.split("\n") if u.strip()]

    if not urls:
        st.error("Please enter at least one URL.")
    else:
        with st.spinner("Running extraction pipeline..."):
            start = time.time()
            result = cached_run(urls)
            duration = round(time.time() - start, 2)

        st.success(f"Extraction completed in {duration} seconds")
        # Display output 
        for item in result:
            st.subheader(f"📦 Module: {item['module']}")
            st.write(item["Description"])
            st.caption(f"Confidence: {item['confidence']}")

            with st.expander("Submodules"):
                for sub, data in item["Submodules"].items():
                    st.markdown(f"**{sub}**")
                    st.write(data["description"])
                    st.caption(f"Confidence: {data['confidence']}")
        #  Download 
        st.download_button(
            "Download JSON Output",
            data=json.dumps(result, indent=2),
            file_name="final_output.json",
            mime="application/json"
        )
