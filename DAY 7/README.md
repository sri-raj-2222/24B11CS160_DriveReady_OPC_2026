# Bakery Order Bot (DAY7)

A CLI-based bakery order assistant built with **LangGraph** and **Groq** (`langchain-groq`). It extracts structured cake orders from customer messages, pauses for human-in-the-loop owner approval, and saves confirmed orders to a CSV file.

---

## How to Create and Use a Virtual Environment

### 1. Create the virtual environment

Open a terminal in the project folder (`DAY7`) and run:

```bash
python -m venv .venv
```

*(Note: A `.venv` folder already exists in this directory. If you want to recreate it from scratch, delete `.venv` first or choose a different environment name.)*

### 2. Activate the virtual environment

- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
  > If PowerShell blocks script execution, run:
  > `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

- **Windows (Command Prompt / CMD):**
  ```cmd
  .venv\Scripts\activate.bat
  ```

- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Install dependencies

Once the virtual environment is activated, install the required packages:

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Ensure `.env` in the project root contains your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Run the application

```bash
python app.py
```

Type a customer order when prompted (for example: `Hi, I'm Rajesh, 3 plum cakes for december 1`), then approve (`yes`) or decline (`no`) as the owner. Type `quit` to exit.

---

## File & Folder Descriptions

| File / Folder | Description |
| --- | --- |
| `app.py` | Main CLI entry point. Runs an interactive loop that assigns a unique `thread_id` per order, invokes the LangGraph workflow, prompts the owner when an `__interrupt__` occurs, and resumes the graph with `Command(resume=...)`. |
| `graph.py` | Defines the `Order` Pydantic model (`name`, `item`, `qty`, `date`, `eggless`), `BakeryState`, and the LangGraph `StateGraph` (`sales` → `owner_approval` → `operations` or `decline`) with an `InMemorySaver` checkpointer. |
| `tools.py` | Loads `.env`, initializes the `ChatGroq` model (`openai/gpt-oss-120b`), defines `MENU` prices (`plum cake`: 500, `chocolate cake`: 650, `cupcake`: 80), and implements `save_order()` to append approved orders to `data/orders.csv`. |
| `requirements.txt` | Lists the Python package dependencies (`langchain`, `langchain-groq`, `langgraph`, `chromadb`, `python-dotenv`, `pydantic`). |
| `.env` | Stores environment variables such as `GROQ_API_KEY` loaded by `python-dotenv`. |
| `data/orders.csv` | Stores confirmed orders (`name`, `item`, `qty`, `date`, `eggless`, `total`) written by `save_order()`. |
| `tests/test.csv` | Contains sample customer Q&A test cases (`question`, `must_include`). |
| `.venv/` | Local Python virtual environment directory. |
| `__pycache__/` | Auto-generated Python bytecode cache directory. |
| `.gitignore/` | Directory currently holding ignored/local artifacts (`data/`, `__pycache__/`, `.env`, `credentials.json`). |
