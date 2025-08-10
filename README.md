\# LLaMA Text Summarizer



This is a simple AI project that uses the LLaMA model (via Ollama) to summarize text.



It has:

\- A \*\*FastAPI backend\*\* (`backend/main.py`)

\- A \*\*Streamlit frontend\*\* (`frontend/app.py`)

\- Local \*\*LLaMA model via Ollama\*\*



\## Setup



1\. Clone the repo

git clone https://github.com/Damilola-Dhikrah/llama-text-summarizer.git

cd llama-text-summarizer



2\. Create and activate a virtual environment

python -m venv venv

\# Windows PowerShell

.\\venv\\Scripts\\Activate



3\. Install dependencies

pip install -r requirements.txt



4\. Install Ollama \& pull LLaMA model

\- Download Ollama: https://ollama.com

\- Pull the model:

ollama pull llama2



\## Run



Option 1 — Separate windows:

\- Backend (Terminal 1):

uvicorn backend.main:app --reload --port 8000

\- Frontend (Terminal 2):

streamlit run frontend/app.py

Then open http://localhost:8501 in your browser.



Option 2 — One click (bonus):

\- Double-click start.bat in the project folder.



\## Project Structure

text-summarizer-llama/

├── backend/

│   └── main.py

├── frontend/

│   └── app.py

├── venv/

├── requirements.txt

├── start.bat

└── README.md



