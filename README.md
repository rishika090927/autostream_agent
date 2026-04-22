Autostream AI Agent

Project Overview
AutoStream AI Agent is a conversational AI system designed for a SaaS platform that provides automated video editing tools for content creators.

The system converts user conversations into qualified leads using:
- Intent Detection
- Retrieval-Augmented Generation (RAG)
- Tool Execution (Lead Capture)

It simulates a real-world AI sales assistant.

---

Features

1. Intent Detection
The agent classifies user input into:
- Greeting (hi, hello, etc.)
- Product / Pricing inquiry
- High-intent lead (buying intent)

---

2. RAG (Knowledge System)
The agent answers user queries using a local knowledge base containing:
- Pricing plans (Basic, Pro)
- Features of each plan
- Company policies

This ensures accurate and consistent responses.

---

3. Lead Capture Tool
When a user shows high intent, the agent collects:

- Name  
- Email  
- Creator Platform (YouTube / Instagram)

After collecting all details, it triggers:

python
mock_lead_capture(name, email, platform)

1.How to Run the Project Locally

 Open the project folder in VS Code  
 Open terminal (Ctrl + `)  
 Activate virtual environment:
   .\venv\Scripts\Activate.ps1  
 Install dependencies:
   pip install -r requirements.txt  
 Run the application:
   python app.py  

 Start interacting with the agent in terminal

 2.Architechture

The AutoStream AI Agent is built using a modular agentic architecture inspired by frameworks such as LangGraph and AutoGen.
The system is divided into four main components: app.py, agent.py, rag.py, and tools.py. Each module handles a specific responsibility to ensure clean separation of concerns.
The agent.py file manages core reasoning, intent detection, and conversation flow. It decides whether the user is greeting, asking about pricing, or showing high intent to purchase.
The rag.py file implements a Retrieval-Augmented Generation (RAG) pipeline using a local JSON knowledge base. It ensures accurate and structured responses for pricing, features, and company policies.
The tools.py file handles external tool execution, such as lead capture using a mock API function.
State management is implemented using a Python dictionary inside the agent. This allows the system to maintain multi-turn conversation context, such as storing user name, email, and platform step-by-step during lead collection.
Although LangGraph or AutoGen were not used directly, the architecture follows the same agent-based design pattern, making it scalable for production-grade AI systems.


 3.WhatsApp Deployment

The AutoStream AI Agent can be integrated with WhatsApp using WhatsApp Cloud API or Twilio API.
 Workflow:

 User sends a message on WhatsApp  
 Message is received via webhook using a backend server (FastAPI or Flask)  
 The backend forwards the message to the AI Agent  
 The agent processes the message using:
   - Intent detection  
   - RAG-based knowledge retrieval  
   - Lead qualification logic  
 The response is sent back to the user via WhatsApp API  

 Lead Flow:
 When a user shows high intent (e.g., “I want Pro plan”), the agent triggers lead collection:
  - Name  
  - Email  
  - Platform (YouTube/Instagram)  
After collecting all details, the lead is stored using a mock API or database system  

This makes the system fully deployable as a real-world WhatsApp AI sales assistant.