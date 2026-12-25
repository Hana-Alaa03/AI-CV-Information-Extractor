# AI CV Information Extractor

## Project Overview

AI CV Information Extractor is a web application that turns a PDF resume into structured candidate information. Upload a CV, send it to the extraction API, review the results, and download them as JSON.

The Streamlit interface is in this repository. The accompanying notebook demonstrates the model-backed API setup and exposes it through an ngrok tunnel.

## Features

- Upload PDF resumes through a Streamlit interface.
- Extract a candidate's name, email, education, skills, and work experience.
- Use LangChain's `StructuredOutputParser` to parse model responses against a predefined JSON structure.
- Display the extracted details in organized sections.
- Download the results as a JSON file.
- Keep API credentials in environment variables rather than application code.

## Tech Stack

### Frontend Dependencies

- Python
- Streamlit
- Requests
- python-dotenv

### Backend and Model

- FastAPI and Uvicorn
- pyngrok for a public tunnel
- Mistral-Nemo-Instruct-2407 with Transformers
- LangChain `PromptTemplate` and `StructuredOutputParser`
- `PyPDFLoader` for PDF text extraction

The frontend dependencies are listed in [`requirements.txt`](requirements.txt). The API and model dependencies are installed separately in the notebook environment.

## Structured Output Parsing

The extraction pipeline uses LangChain's `ResponseSchema` to define the expected CV information fields and `StructuredOutputParser` to generate formatting instructions and parse the model's response.

Predefined response schemas specify the required fields:

- Full name
- Email
- Education
- Skills
- Work experience

The parser's format instructions are included in the extraction prompt to guide the model toward the expected output structure. After generation, the parser converts the response into structured data that the API returns as JSON.

## System Architecture

```text
User
  |
  v
Streamlit Frontend
  |  PDF upload + API key
  v
FastAPI Endpoint (/extract-cv)
  v
PDF Text Extraction (PyPDFLoader)
  v
PromptTemplate + Format Instructions
  v
Mistral Nemo Model
  v
LangChain StructuredOutputParser
  v
Structured JSON Response
  |
  v
Streamlit Results + JSON Download
```

The notebook provides an example of running the FastAPI service alongside the model and making it reachable through ngrok. The Streamlit app calls the configured API URL; it does not run the model locally.

> **Note:** The backend currently runs in a Kaggle notebook and is exposed through an ngrok tunnel. The notebook session and tunnel must remain active while using the application.

## Project Structure

```text
.
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── assets/
│   └── screenshots/
│       └── app-upload-screen.png
├── notebooks/
│   └── cv_extraction_api.ipynb
└── styles/
    └── style.css
```

## Installation & Setup

1. Clone the repository and change into its directory:

   ```bash
   git clone https://github.com/Hana-Alaa/AI-CV-Information-Extractor.git
   cd AI-CV-Information-Extractor
   ```

2. Create and activate a virtual environment:

   **Windows (PowerShell):**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install the frontend dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and set the API values as described below.
5. Start the frontend:

   ```bash
   streamlit run app.py
   ```

## API Configuration

Set these variables in your local `.env` file:

```dotenv
API_URL=https://YOUR-NGROK-URL/extract-cv
API_KEY=YOUR_API_KEY
```

- Set `API_URL` to the `/extract-cv` endpoint printed by the API notebook.
- Set `API_KEY` to the same API key configured for the API service.
- Keep `.env` private; do not commit API keys or other secrets.

The API expects a PDF upload under the `file` form field and an `Authorization: Bearer <API_KEY>` header. It returns the extracted information in an `extracted_data` object.

## Screenshots

### Resume Upload

![CV Information Extractor resume upload screen](assets/screenshots/app-upload-screen.png)
<<<<<<< HEAD

=======
