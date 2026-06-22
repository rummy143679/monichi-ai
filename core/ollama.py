import requests

def call_ollama(prompt: str):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        response.raise_for_status()

        data = response.json()
        return data.get("response", "")

    except Exception as e:
        print("Ollama Error:", e)
        return "Error generating response"