import json
import os
import streamlit as st

from agent.llm_client import OllamaLLMClient
from crawler.crawler import DocumentationCrawler
from parser.html_cleaner import HTMLCleaner
from parser.content_extractor import ContentExtractor
from agent.module_agent import ModuleExtractionAgent


# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Pulse Module Extraction AI Agent", layout="wide")

st.title("📘 Pulse – Module Extraction AI Agent")
st.write(
    "Extracts structured product modules and submodules directly from help documentation."
)

url = st.text_input(
    "Enter documentation URL",
    placeholder="https://www.chargebee.com/docs/2.0/subscriptions.html",
)

max_pages = st.slider(
    "Max pages to crawl",
    min_value=3,
    max_value=50,
    value=5,
    step=1
)

if st.button("🚀 Extract Modules"):
    if not url:
        st.error("Please enter a valid URL")
    else:
        with st.spinner("Crawling and processing documentation..."):
            # Step 1: Crawl
            crawler = DocumentationCrawler(url, max_pages=max_pages)
            pages = crawler.crawl()

            if not pages:
                st.error("No documentation pages found.")
            else:
                cleaner = HTMLCleaner()
                extractor = ContentExtractor()

                all_sections = []

                # Step 2–3: Clean & Extract Sections
                for page in pages:
                    blocks = cleaner.process(page["html"])
                    sections = extractor.extract_sections(blocks)
                    all_sections.extend(sections)

                # Step 4: AI Agent
                llm_client = OllamaLLMClient(model="llama3")
                agent = ModuleExtractionAgent(llm_client)

                result = agent.extract_modules(all_sections)

                # -----------------------------
                # Save output to JSON file
                # -----------------------------
                os.makedirs("output", exist_ok=True)
                output_path = os.path.join("output", "sample_output.json")

                with open(output_path, "w", encoding="utf-8") as f:
                    json.dump(result, f, indent=2, ensure_ascii=False)

                st.success(f"Output saved to {output_path}")

                # -----------------------------
                # Display result
                # -----------------------------
                if not result:
                    st.warning("No structured modules extracted.")
                else:
                    st.success("Module extraction completed successfully!")

                st.json(result)
