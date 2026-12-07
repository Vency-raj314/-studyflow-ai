# StudyFlow AI — Smart Student Study Planner

StudyFlow AI is a small, working student productivity prototype built with Python and Streamlit. It helps students organize academic tasks, track progress, and identify what to work on next.

## Features
- Add tasks with subject, due date, and priority
- Mark tasks as completed
- View total, completed, and overdue task counts
- Sort pending tasks by priority and due date
- Get a simple next-task recommendation and study tips

## Run locally

1. Install Python 3.10 or newer.
2. Clone this repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/studyflow-ai.git
   cd studyflow-ai
   ```
3. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   streamlit run app.py
   ```

## Project status
This is a functional prototype. Task data is held in Streamlit session state and is not saved to a permanent database. The "smart" recommendation uses priority and due-date rules; it does not call an external AI service or train an ML model.

## Tech stack
- Python
- Streamlit
- Pandas

## Future improvements
- Persistent database storage
- User authentication
- Calendar integration
- AI-generated study schedules
