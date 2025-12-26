Pulse – Module Extraction AI Agent
Overview

The Pulse Module Extraction AI Agent is an intelligent system that automatically extracts product modules and submodules from documentation-based help websites.

It converts unstructured help documentation into a structured, product-level view, enabling product teams to quickly understand feature breakdowns, workflows, and responsibilities.

This project is built as part of the Pulsegen.io assignment using an agentic AI approach.

Problem Statement

Documentation websites are large, unstructured, and difficult to analyze at scale.
Product managers need a way to automatically identify:

Core product modules

Submodules under each module

Clear descriptions grounded in official documentation

Manual analysis is slow and error-prone.
This project automates that process.

Solution Approach

The system uses a multi-stage AI pipeline:

Documentation URL
        ↓
Recursive Crawler (domain-restricted)
        ↓
HTML Cleaning & Noise Removal
        ↓
Structured Section Extraction
        ↓
AI Agent (Module & Submodule Inference)
        ↓
Structured JSON Output

Architecture Overview
1. Crawler

Recursively crawls documentation pages

Restricts traversal to the same domain

Filters out non-documentation assets (PDFs, images, videos)

Prevents duplicate crawling using URL normalization

2. HTML Cleaning

Removes headers, footers, navigation bars, scripts

Extracts only meaningful documentation content

Preserves semantic structure (headings, paragraphs, lists)

3. Content Extraction

Groups text under headings (h1, h2, h3)

Maintains document hierarchy

Produces structured sections for AI processing

4. AI Module Extraction Agent

Uses a constrained LLM-based reasoning agent

Identifies:

Top-level product modules

Submodules under each module

Generates accurate descriptions using only extracted content

Enforces strict JSON output to avoid hallucinations

5. Streamlit Interface

Simple UI for entering documentation URLs

Executes full pipeline end-to-end

Displays extracted modules in real time

Folder Structure
pulse-module-extractor/
│
├── crawler/
│   ├── crawler.py
│   └── url_utils.py
│
├── parser/
│   ├── html_cleaner.py
│   └── content_extractor.py
│
├── agent/
│   ├── module_agent.py
│   └── prompt_templates.py
│
├── output/
│   └── sample_output.json
│
├── app.py
├── requirements.txt
└── README.md

Installation & Setup
1. Clone the repository
git clone <repository-url>
cd pulse-module-extractor

2. Install dependencies
pip install -r requirements.txt

3. Run the application
streamlit run app.py

Example Usage

Launch the Streamlit application

Enter a documentation URL (e.g. https://help.instagram.com)

Set the maximum number of pages to crawl

Click Extract Modules

View structured module & submodule output in JSON format

Sample Output
[
  {
    "module": "Account Settings",
    "Description": "Features related to managing account preferences and security.",
    "Submodules": {
      "Change Password": "Allows users to securely update their account password.",
      "Deactivate Account": "Explains how users can temporarily disable their account."
    }
  }
]

Assumptions

Documentation websites use heading-based structure

Only publicly accessible documentation pages are crawled

AI agent relies strictly on extracted documentation content

Limitations

Deeply nested or poorly structured documentation may reduce accuracy

Currently supports HTML documentation only

LLM output quality depends on prompt adherence

Future Improvements

Add confidence scores for each module

Support multiple documentation URLs in a single run

Introduce caching for previously processed URLs

Add API endpoints for integration

Dockerize the application

Key Design Decisions

Separation of concerns across crawler, parser, and agent layers

Agentic AI approach instead of rule-based extraction

Strict schema enforcement to prevent hallucinations

Provider-agnostic LLM design for future scalability

Testing

The system was tested on multiple documentation sources, including:

WordPress Documentation

Chargebee Documentation

Zluri Help Center

Neo.space Support Portal

Author

Barath Kumar S
B.Tech CSE (Honors in Financial Technologies)
SRM Institute of Science and Technology