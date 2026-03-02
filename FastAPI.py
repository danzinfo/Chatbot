from fastapi import FastAPI

app=FastAPI()

class Agent:

    def __init__(self,name:str):
        self.name=name


    def respond(self,message:str) ->str:
        return f"{self.name} says: I heard '{message}'"
        
agent=Agent("Helper bot")

@app.get("/chat")

def chat(message:str):
    return {"response":agent.respond(message)}

