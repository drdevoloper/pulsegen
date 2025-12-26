📘 Pulse – Module Extraction AI Agent
Overview

The Pulse Module Extraction AI Agent is an intelligent system that automatically extracts product modules and submodules from documentation-based help websites.

It converts unstructured help documentation into a structured, product-level representation, enabling product teams to quickly understand feature breakdowns, workflows, and responsibilities.

This project was developed as part of the Pulsegen.io assignment, following an agentic AI-based approach.

Problem Statement

Documentation websites are often:

Large and unstructured

Difficult to analyze at scale

Time-consuming to interpret manually

Product managers and technical teams need a way to automatically identify:

Core product modules

Submodules under each module

Clear, documentation-grounded descriptions

Manual analysis is slow, inconsistent, and error-prone.
This project automates that process.

Solution Approach

The system follows a multi-stage AI pipeline:

Documentation URL
        ↓
Recursive Crawler (Domain Restricted)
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

Filters non-documentation assets (PDFs, images, videos)

Prevents duplicate crawling using URL normalization

2. HTML Cleaning

Removes headers, footers, navigation bars, and scripts

Extracts meaningful documentation content only

Preserves semantic structure (headings, paragraphs, lists)

3. Content Extraction

Groups content under headings (h1, h2, h3)

Maintains document hierarchy

Produces structured sections for AI processing

4. AI Module Extraction Agent

Uses a constrained LLM-based reasoning agent

Identifies:

Top-level product modules

Submodules under each module

Generates accurate descriptions using only extracted content

Enforces strict JSON output to prevent hallucinations

Includes a grounded fallback mechanism for sparse documentation

5. Streamlit Interface

Simple UI for entering documentation URLs

Executes the full pipeline end-to-end

Displays structured output in real time

Saves results to a JSON file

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

Enter a documentation URL

Example: https://www.chargebee.com/docs/2.0/subscriptions.html

Set the maximum number of pages to crawl

Click Extract Modules

View structured module and submodule output in JSON format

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


The output is also saved to:

output/sample_output.json

Assumptions

Documentation websites follow a heading-based structure

Only publicly accessible documentation pages are crawled

The AI agent relies strictly on extracted documentation content

Limitations

Deeply nested or poorly structured documentation may reduce accuracy

Client-side rendered (JS-heavy) documentation may limit crawling

LLM output quality depends on documentation clarity

Future Improvements

Add confidence scores for extracted modules

Support multiple documentation URLs in a single run

Introduce caching for previously processed URLs

Expose REST APIs for integration

Dockerize the application for deployment

Key Design Decisions

Clear separation of concerns across crawler, parser, and agent layers

Agentic AI approach instead of rule-based extraction

Strict schema enforcement to prevent hallucination

Provider-agnostic LLM design for future scalability

Testing

The system was tested on multiple B2B documentation sources:

WordPress Documentation

Chargebee Documentation

Zluri Help Center

Neo.space Support Portal

Sample test cases and observations are documented separately.

Visual Demonstration

A short demo video (≤ 5 minutes) demonstrating:

Input URL usage

End-to-end processing

Structured JSON output

Saved output file

(Video link to be added)

Author

Barath Kumar S
B.Tech CSE (Honors in Financial Technologies)
SRM Institute of Science and Technology