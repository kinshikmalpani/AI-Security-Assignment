# AI-Security-Assignment
This is a hiring assessment for AI Security Engineer at AccuKnox

## Assignment 1: Python and SQLite

| Task | Solution | Output |
| --- | --- | --- |
| API data retrieval and storage | [books.py](assignment1/books.py) | Fetches five books from Open Library, stores their title, author and first publication year in `books.db`, and prints the stored records. |
| Data processing and visualization | [scores.py](assignment1/scores.py) and [scores_api.py](assignment1/scores_api.py) | Fetches 15 fictional students through a local REST API, prints the average, and saves and displays a bar chart. |
| CSV import | [users.py](assignment1/users.py) | Imports valid names, emails and ages from `users.csv` into `users.db`, then prints the stored records. |

**Most complex Python code:** [SmartPark - sessions.py](https://github.com/kinshikmalpani/smartpark/blob/main/backend/routes/sessions.py)

**Most complex database code:** [Walmart Sales Data Analysis - queries.sql](https://github.com/kinshikmalpani/Walmart-Sales-Data-Analysis/blob/main/queries.sql)

### Setup

Tested with Python 3.13. Run all commands from the project root:

```bash
python -m pip install -r assignment1/requirements.txt
```

Dependencies: `requests`, `matplotlib`, `fastapi` and `uvicorn`. SQLite support is included with Python.

### Books and CSV import

```bash
python assignment1/books.py
python assignment1/users.py
```

The books script requires internet access. Both databases are stored in `assignment1/`. Records with matching book IDs or user emails are updated on repeated runs.

The supplied CSV contains 22 rows: 15 unique valid users, one duplicate and six invalid rows. The import skips missing names, invalid email formats and missing, non-integer or negative ages. The duplicate email is stored only once.

### Student scores

Start the mock API in terminal 1:

```bash
python -m uvicorn scores_api:app --app-dir assignment1 --host 127.0.0.1 --port 8000
```

Leave it running, then run the client in terminal 2:

```bash
python assignment1/scores.py
```

The API reads [students.json](assignment1/students.json) and serves it at `http://127.0.0.1:8000/students`. The client fetches the data using `requests.get()`.

Expected average: **74.80** (`1122 / 15`). The chart shows student names, scores and a labelled average line, and is saved as [student_scores.png](assignment1/student_scores.png). Close the chart window to finish the client; press Ctrl+C in terminal 1 to stop the API.

The sample contains one equally weighted score per student, from 0 to 100. The client assumes the API is running and returns valid, non-empty data. No paid API or API key is needed. Each run overwrites the chart. A graphical desktop is needed to display it; use `MPLBACKEND=Agg` when running without a display.

## Assignment 2: AI and LLM Concepts

- [Self-rating](assignment2/selfRating.md): B for LLM, Deep Learning, AI and ML.
- [LLM chatbot architecture](assignment2/llmArchitechture/llmArchitecture.md), with an [image diagram](<assignment2/llmArchitechture/llm architecture.png>) and a [text diagram](<assignment2/llmArchitechture/llm architecture.txt>).
- [Vector databases](assignment2/vectorDatabases.md).

## Assignment 3: Project

[AgentGuard](https://github.com/kinshikmalpani/AgentGuard) - a scoped educational reimplementation of CaMeL's prompt-injection defenses.

See [assignment3.md](assignment3/assignment3.md) for the project link and three lines explaining its technical challenges.
