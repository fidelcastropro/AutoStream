#  AutoStream – Social-to-Lead Agentic Workflow

---

##  How to Run the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/autostream-agent.git
cd autostream-agent
```

### 2. Create Virtual Environment

```bash
python -m venv autostream-env
autostream-env\Scripts\activate   # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Add API Key

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_api_key_here
```

### 5. Run the Application

```bash
python main.py
```

---

##  Architecture Explanation

This system is built using **LangGraph** to implement a stateful agentic workflow. LangGraph was chosen over traditional LangChain chains because it provides explicit control over execution using graph-based nodes and shared state, which is essential for multi-step workflows like lead capture.

The architecture follows a hybrid approach where the **LLM handles reasoning tasks** such as intent detection, entity extraction, and response generation, while a **Finite State Machine (FSM)** implemented in code controls the conversation flow. This ensures deterministic behavior and prevents unreliable outcomes such as hallucinated data or premature tool execution.

State is managed using a centralized dictionary that persists across multiple conversation turns. It stores user messages, detected intent, extracted entities (name, email, platform), and the current lead collection stage. The FSM uses this state to dynamically decide the next action, ensuring that only missing information is requested and previously collected data is reused.

This design results in a robust, scalable, and production-ready conversational agent.

---

##  WhatsApp Integration Using Webhooks

To deploy this agent on WhatsApp, we can use the **Twilio WhatsApp API**, which enables communication via webhooks.

A backend server (Flask or FastAPI) is set up with a public URL that acts as a webhook endpoint. Whenever a user sends a message on WhatsApp, Twilio forwards the message to this endpoint.

The workflow is as follows:

1. User sends a message via WhatsApp
2. Twilio sends the message to the webhook (HTTP POST request)
3. The backend extracts the message and user identifier (phone number)
4. The message is passed to the agent (`agent_node`) along with the stored state
5. The agent processes the input and generates a response
6. The backend sends the response back to Twilio using its API
7. Twilio delivers the response back to the user

To maintain conversation continuity, user state is stored using the phone number as a key (in memory or database).

This setup enables real-time, scalable deployment of the AI agent on WhatsApp.

---

##  Project Overview

This project implements a **Conversational AI Agent** for a fictional SaaS platform called **AutoStream**, which provides automated video editing tools for content creators.

The goal is to convert user conversations into **qualified business leads** through intelligent interaction.

---

##  Key Features

### 1. Intent Identification

The agent classifies user input into:

* Greeting
* Inquiry (pricing / product questions)
* High Intent (ready to sign up)

---

### 2. RAG-Based Knowledge Retrieval

The agent uses a **local knowledge base (`knowledge.md`)** to answer:

* Pricing plans
* Features
* Company policies

---

### 3. Lead Capture (Tool Execution)

When high intent is detected, the agent collects:

* Name
* Email
* Platform

Then triggers a mock backend function:

```python
def mock_lead_capture(name, email, platform):
    print(f"Lead captured successfully: {name}, {email}, {platform}")
```

---

### 4. Stateful Conversation (Memory)

The agent maintains context across multiple turns using:

* LangGraph state
* Conversation history
* FSM-based lead tracking

---

##  System Architecture

```text
User Input
   ↓
LangGraph Controller
   ↓
Agent (FSM + Logic)
   ↓
LLM (Reasoning)
   ↓
RAG (Knowledge Base)
   ↓
Tool (Lead Capture)
```

---
##  Tech Stack

* Python 3.10
* LangGraph
* LangChain
* Groq (LLaMA 3.1)
* Streamlit (optional UI)
* Python-dotenv

---

##  Example Conversation

```text
User: Hi, tell me about your pricing
Agent: (returns pricing details)

User: I want to try the Pro plan
Agent: Great! What's your name?

User: Fidel
Agent: Please share your email.

User: fidel@gmail.com
Agent: Which platform do you create content on?

User: YouTube
 Lead captured successfully: Fidel, fidel@gmail.com, YouTube
```

---


##  Key Design Principle

> LLM for intelligence, FSM for control

This ensures:

* Reliable workflow
* No repeated questions
* No premature tool execution
* Accurate lead capture

---

##  Author

**Antony Fidel Castro A**
Machine Learning Intern Assignment – ServiceHive
