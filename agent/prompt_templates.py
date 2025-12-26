MODULE_EXTRACTION_PROMPT = """
You are an expert product documentation analyst.

CRITICAL INSTRUCTIONS:
- You MUST respond with ONLY valid JSON.
- DO NOT include explanations, markdown, comments, or extra text.
- DO NOT wrap the JSON in ``` or any formatting.
- If unsure, return an empty JSON array [].

Your task is to analyze the following documentation content and extract
structured product information.

IMPORTANT RULES:
1. Use ONLY the information provided in the content below.
2. Do NOT infer, assume, or invent any features.
3. Group related functionalities logically.
4. Avoid duplicate or overlapping modules.
5. Descriptions must be factual and grounded in the content.

CONTENT:
---------------------
{content}
---------------------

OUTPUT FORMAT (STRICT JSON ARRAY):
[
  {{
    "module": "Module Name",
    "Description": "Detailed description of the module based only on the content.",
    "Submodules": {{
      "Submodule Name": "Detailed description based only on the content."
    }}
  }}
]
"""
