AI Agent Chatbot:

FastAPI • Hugging Face LLM • Docker • Render Deployment

An AI-powered chatbot web application built using FastAPI and integrated with a Large Language Model via the Hugging Face Inference API.
The application features a responsive frontend interface, secure API integration, Docker-based containerization, and cloud deployment on Render.

Live Demo:
https://chatbot-yud5.onrender.com

Project Overview:

This project demonstrates how to build and deploy a full-stack AI chatbot application using modern backend and cloud deployment practices.

Key Features:

•	Real-time AI-powered conversational interface
•	FastAPI backend with RESTful API design
•	Integration with Hugging Face hosted LLM
•	Secure API key management using environment variables
•	Docker containerization
•	Cloud deployment on Render
•	Clean, animated frontend UI
•	Error handling for API failures

System Architecture:

User Browser
     ↓
index.html (Frontend UI)
     ↓
Fetch API (JavaScript)
     ↓
FastAPI Backend (/chat endpoint)
     ↓
HuggingFaceAgent Class
     ↓
Hugging Face LLM API
     ↓
Response Returned to Frontend

AI Integration:

The chatbot communicates with a hosted LLM via:
•	Provider: Hugging Face
•	Endpoint: https://router.huggingface.co/v1/chat/completions
•	Model: openai/gpt-oss-120b:groq
The backend formats structured chat messages and sends them to the API using a secure Bearer token.

Project Structure:

├── main.py               # Main FastAPI application & AI integration
├── fastAPI.py            # Initial prototype chatbot (development version)
├── index.html            # Frontend chat interface
├── requirements.txt      # Python dependencies
├── Dockerfile            # Container build configuration
├── docker-compose.yml    # Multi-service container configuration
└── README.md             # Project documentation

File Breakdown:

main.py
•	Creates FastAPI application
•	Defines /chat endpoint
•	Integrates Hugging Face API
•	Handles JSON parsing and error responses
•	Serves index.html

index.html

•	Provides animated chat UI
•	Sends asynchronous requests using fetch()
•	Displays user and AI messages dynamically
•	Supports Enter key for message submission

fastAPI.py

•	Early prototype version of the chatbot
•	Used during initial development before AI API integration

requirements.txt

Lists project dependencies:
•	fastapi
•	uvicorn
•	requests

Dockerfile

•	Uses lightweight Python base image
•	Installs dependencies
•	Exposes port 8000
•	Launches FastAPI with Uvicorn

docker-compose.yml

•	Builds Docker image
•	Maps container ports
•	Loads environment variables from .env


Installation & Local Setup:

1.Clone Repository
git clone https://github.com/your-username/your-repo-name.git

cd your-repo-name

2.Create Environment Variable
Create a .env file:
HF_API_KEY=your_huggingface_api_key

3.Run Without Docker

pip install -r requirements.txt
uvicorn main:app --reload

Open:
http://127.0.0.1:8000

4.Run Using Docker
docker-compose up --build

Open:
http://localhost:8000

Deployment:

The application is containerized using Docker and deployed on Render.

Deployment Flow:

1.	Push code to GitHub
2.	Connect repository to Render
3.	Render builds Docker image
4.	Environment variables are injected
5.	Application is served publicly

Security Considerations:

•	API key stored using environment variables
•	No hardcoded credentials
•	Graceful error handling for API failures

Technical Highlights:

•	REST API design with FastAPI
•	Object-Oriented design (HuggingFaceAgent class)
•	External LLM integration
•	Asynchronous frontend communication
•	Containerized microservice architecture
•	Production-style deployment

Future Improvements:

•	Convert /chat from GET to POST
•	Implement streaming responses
•	Add conversation memory
•	Add authentication system
•	Improve UI with React or Vue
•	Add logging & monitoring

Author:

Daniel Chakravarthy

AI & Backend Developer

Project: AI Agent Chatbot

License:

This project is open-source and available under the MIT License.
