# AI CV Information Extractor

## Project Overview

AI CV Information Extractor is a web application that turns a PDF resume into structured candidate information. Upload a CV, send it to the extraction API, review the results, and download them as JSON.

The Streamlit interface is in this repository. The accompanying notebook demonstrates the model-backed API setup and exposes it through an ngrok tunnel.

## Features

- Upload PDF resumes through a Streamlit interface.
- Extract a candidate's name, email, education, skills, and work experience.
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
- Mistral-Nemo-Instruct-2407 with Transformers, LangChain, and PyPDF

The frontend dependencies are listed in [`requirements.txt`](requirements.txt). The API and model dependencies are installed separately in the notebook environment.

## System Architecture

```text
User
  |
  v
Streamlit app (app.py)
  |  PDF upload + Bearer API key
  v
FastAPI endpoint (/extract-cv)
  |  PDF text extraction and model inference
  v
Structured JSON response
  |
  v
Streamlit results view and JSON download
```

The notebook provides an example of running the FastAPI service alongside the model and making it reachable through ngrok. The Streamlit app calls the configured API URL; it does not run the model locally.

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

## Future Improvements

- Add automated tests for extraction and API response validation.
- Improve handling of incomplete or malformed CV data.
- Deploy the backend using a stable API endpoint.
- Support additional resume formats.
