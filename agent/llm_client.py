import subprocess


class OllamaLLMClient:
    """
    Local LLM client using Ollama (LLaMA 3).
    """

    def __init__(self, model="llama3"):
        self.model = model

    def generate(self, prompt: str) -> str:
        result = subprocess.run(
            ["ollama", "run", self.model],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        return result.stdout.decode("utf-8", errors="ignore")
