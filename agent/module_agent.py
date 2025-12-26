import json
from agent.prompt_templates import MODULE_EXTRACTION_PROMPT


class ModuleExtractionAgent:
    def __init__(self, llm_client):
        self.llm = llm_client

    def build_prompt(self, sections):
        content = []

        for section in sections:
            block = f"SECTION TITLE: {section['title']}\n"
            for text in section["content"]:
                block += f"- {text}\n"
            content.append(block)

        return MODULE_EXTRACTION_PROMPT.format(content="\n".join(content))

    def extract_modules(self, sections):
        prompt = self.build_prompt(sections)
        response = self.llm.generate(prompt)

        # ---------- Try LLM JSON extraction ----------
        try:
            start = response.index("{")
            end = response.rindex("}")
            parsed = json.loads(response[start:end + 1])

            if isinstance(parsed, dict):
                return [parsed]
            if isinstance(parsed, list):
                return parsed
        except Exception:
            pass

        # ---------- FALLBACK: section-title grounding ----------
        modules = []
        seen = set()

        for section in sections:
            title = section.get("title", "").strip()
            if not title:
                continue

            key = title.lower()
            if key in seen:
                continue
            seen.add(key)

            modules.append({
                "module": title,
                "Description": "Derived directly from documentation section title.",
                "Submodules": {}
            })

            if len(modules) >= 5:
                break

        return modules
