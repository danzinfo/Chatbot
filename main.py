from fastapi import FastAPI
import requests
import os

HF_API_KEY = os.getenv("HF_API_KEY")  # set with: setx HF_API_KEY "your_token"
API_URL = "https://router.huggingface.co/v1/chat/completions"
MODEL = "openai/gpt-oss-120b:groq"


class HuggingFaceAgent:
    def __init__(self, name: str, api_key: str):
        self.name = name
        self.api_key = api_key

    def respond(self, message: str) -> str:
        headers = {"Authorization": f"Bearer {os.environ['HF_API_KEY']}"}
        payload = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": f"You are {self.name}, a helpful AI Agent."},
                {"role": "user", "content": message}
            ]
        }
        response = requests.post(API_URL, headers=headers, json=payload)

        try:
            data = response.json()
        except Exception:
            return f"{self.name}: Sorry, invalid response. Status: {response.status_code}, Text: {response.text}"

        try:
            return f"{self.name}: " + data["choices"][0]["message"]["content"]
        except Exception:
            return f"{self.name}: Sorry, something went wrong. Response: {data}"

app = FastAPI()
agent = HuggingFaceAgent("Chat Agent-A", HF_API_KEY)

@app.get("/chat")
def chat(message: str):
    return {"response": agent.respond(message)}


from fastapi.responses import FileResponse

@app.get("/")

def root():
    return FileResponse("index.html")



#Note:
#-----

##What’s Happening in the program:
##--------------------------------
##FastAPI exposes a /chat endpoint.
##
##You send a GET request with a message query parameter.
##
##The agent responds with JSON containing the AI’s reply.
##
##Each request is independent — no memory of past turns.


##How to Chat Continuously:
##-------------------------
##To make it feel like a real chat app, you need a front‑end interface that:
##
##Lets you type messages into a text box.
##
##Sends them to your FastAPI backend (/chat).
##
##Displays the agent’s replies in a chat window.
##
##Optionally keeps track of conversation history.

