Conversational AI Chatbot with Contextual Memory
📌 Project Overview

This project is a Conversational AI Chatbot built using Streamlit and LangChain, integrated with a Large Language Model (OpenAI GPT).
The chatbot supports contextual memory, allowing it to remember previous user inputs within a session and respond in a human-like, context-aware manner.

🧠 Key Features

Context-aware conversations using LangChain memory

Session-based conversational history

Interactive and clean Streamlit UI

Secure API key handling using environment variables

Easily deployable on Streamlit Cloud

⚠️ Important Notice: OpenAI API Key Requirement
Why the App May Not Run or Deploy

This application requires an OpenAI API key to function.

If the API key is missing, invalid, or not configured correctly, the app:

Will not generate responses

May fail to start

May show runtime errors during deployment

This behavior is expected and is not a bug in the code.

🔑 How to Fix OpenAI API Key Issues
✅ Local Setup (VS Code / Local Machine)

Create a file named .env in the project root.

Add your OpenAI API key:

OPENAI_API_KEY=your_openai_api_key_here


Make sure the file is NOT committed to GitHub (included in .gitignore).

☁️ Streamlit Cloud Deployment

When deploying on Streamlit Community Cloud, .env files are not used.

Instead:

Go to App Settings → Secrets

Add the following:

OPENAI_API_KEY="your_openai_api_key_here"


Save and restart the app.

❗ Common Errors and Their Causes
Error	Cause
App loads but no response	Missing or invalid OpenAI API key
AuthenticationError	Incorrect API key
RateLimitError	OpenAI free quota exceeded
App crashes on deploy	API key not added in Streamlit Secrets
Works locally but not online	.env not supported on Streamlit Cloud
🔐 Security Note

API keys are never hardcoded

Environment variables are used for security

.env files are excluded from version control

🚀 Deployment Status

If this project is not currently live, it is due to API key restrictions or usage limits, not due to code issues.

Once a valid OpenAI API key is provided, the application runs and deploys successfully.

🧪 Example Usage
User: My name is Tara  
Bot: Nice to meet you, Tara!  

User: What is my name?  
Bot: Your name is Tara.

🧠 Learning Outcome

This project demonstrates:

Real-world API key management

Handling third-party service dependencies

Conversational memory implementation

Practical deployment considerations

📌 Final Note for Reviewers / Recruiters

If the application is not responding, please ensure that a valid OpenAI API key has been configured.
The project structure, logic, and deployment pipeline are production-ready.
