# Day 8 – Multi-Agent Bakery Management System

An AI-powered, command-line bakery assistant built with **LangChain, LangGraph, and Groq**. The application uses a supervisor to coordinate specialized agents for customer support, marketing, and order operations. It supports human approval before an order is confirmed and stores approved orders in a CSV file.

## Features

- **Supervisor routing:** Selects the appropriate worker based on the incoming request.
- **Sales and customer support:** Answers customer questions and gathers the details needed to place an order.
- **Structured order extraction:** Uses a Pydantic schema to extract and validate customer, item, quantity, pickup date, and eggless preference.
- **Menu pricing:** Calculates order totals using the bakery menu.
- **FAQ retrieval:** Uses ChromaDB to retrieve relevant bakery policy information.
- **Opening-hours lookup:** Answers questions about bakery operating hours.
- **Marketing assistant:** Drafts short social-media posts for owner requests.
- **Human-in-the-loop approval:** Pauses for the owner to approve or reject an order before it is saved.
- **Order persistence and invoice:** Saves approved orders to `data/orders.csv` and displays a confirmation invoice.
- **Logging:** Records workflow activity and errors in `team.log`.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application implementation |
| LangChain | LLM integration and tool calling |
| LangGraph | Multi-agent workflow and state management |
| Groq | Language model inference through `ChatGroq` |
| Pydantic | Structured output and order validation |
| ChromaDB | Persistent vector store for FAQ retrieval |
| python-dotenv | Loads environment variables from `.env` |
| CSV | Stores confirmed bakery orders |

## Project Structure

```text
Day8/
├── app.py              # CLI entry point and human approval interaction
├── agents.py           # Sales, marketing, approval, operations and decline workers
├── team.py             # Shared state, supervisor and LangGraph workflow
├── tools.py            # LLM setup, menu, bakery tools, FAQ vector store and CSV saving
├── requirements.txt    # Python dependencies
├── data/
│   ├── orders.csv      # Confirmed orders (created/updated by the application)
│   └── chroma/         # Persistent ChromaDB data (created/updated by the application)
├── tests/
│   └── test.csv        # Sample test data
└── team.log            # Runtime log file (created/updated when the app runs)
```

## Workflow

```text
Customer / Owner Message
          |
          v
      Supervisor
          |
     +----+----------------+
     |                     |
  Customer request      Owner request
     |                     |
     v                     v
 Sales Agent          Marketing Agent
     |
     v
Order details complete?
     |
     v
Owner Approval (human-in-the-loop)
     |
  +--+--+
  |     |
 Yes    No
  |     |
  v     v
Operations  Decline
  |
  v
Save order to CSV + Generate invoice
```

The supervisor routes each request to the appropriate worker. A completed order is not saved until the owner approves it. The graph uses an in-memory checkpointer to resume execution after the approval interrupt.

## Setup and Installation

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd Day8
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this for the current terminal session and try activation again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Add your own valid Groq API key. Never commit `.env` or expose your API key in GitHub.

### 6. Run the application

```bash
python app.py
```

## Usage Examples

When the application starts, enter a customer or owner message in the terminal.

**Customer price question:**

```text
What is the price of 3 cupcakes?
```

**Customer order:**

```text
Hi, I'm Raj. I want 3 cupcakes for Dec 10.
```

Provide any missing order details when the sales agent asks for them. When the order is complete, the application displays the order details and asks the owner:

```text
yes / no:
```

- Enter `yes` to approve and save the order.
- Enter `no` to decline the order.

**Owner marketing request:**

```text
Owner: Write an Instagram post for our bakery.
```

**Exit:**

```text
quit
```

## Bakery Menu

The current menu and prices are defined in `tools.py`.

| Item | Price (INR) |
|---|---:|
| Plum cake | ₹500 |
| Chocolate cake | ₹650 |
| Cupcake | ₹80 |

These are the values configured in the project code and can be changed in `tools.py`.

## Main Modules

- **`app.py`** – Starts the interactive CLI, creates a unique thread ID for each request, handles graph interrupts, and resumes the workflow after owner input.
- **`team.py`** – Defines the shared graph state, supervisor decision logic, routing, and compiled LangGraph workflow.
- **`agents.py`** – Defines the Pydantic order schemas and the sales, marketing, owner-approval, operations, and decline workers.
- **`tools.py`** – Configures the Groq model, menu, opening hours, FAQ collection, tools, and approved-order CSV storage.

## Data and Configuration

- `GROQ_API_KEY` must be configured in `.env`.
- FAQ information and bakery opening hours are currently defined in `tools.py`.
- ChromaDB persists its local collection under `data/chroma/`.
- Approved orders are appended to `data/orders.csv`.
- Application logs are written to `team.log`.

## Security and GitHub Notes

Before pushing this project, make sure your repository ignores local secrets and generated files. Create a **`.gitignore` file** in the project root with entries such as:

```gitignore
.env
.venv/
__pycache__/
*.py[cod]
team.log
data/chroma/
```

Do not upload API keys, credentials, virtual environments, Python cache files, or private customer/order data. If `data/orders.csv` contains real customer information, keep it out of the public repository. The sample test CSV can be committed if it contains no private data.

## Current Scope

This is a local CLI learning project demonstrating supervisor-based agent routing, tool use, structured extraction, retrieval, human approval, and workflow orchestration. It is not yet a deployed web application or a production order-management service.

---

**Learning focus:** Multi-agent systems · LangGraph workflows · Supervisor routing · Tool calling · Structured outputs · RAG with ChromaDB · Human-in-the-loop approval
