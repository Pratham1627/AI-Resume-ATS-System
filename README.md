# 🎯 AI Resume ATS Analyzer

> AI-powered Resume Analysis • ATS Scoring • Job Description Matching • NLP Insights

## 🌐 Live Demo

Frontend: https://...

Backend API Docs: https://.../docs

A live demo will be available soon.

![Python](https://img.shields.io/badge/Python-3.12-blue)

![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)

![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B)

![License](https://img.shields.io/badge/License-MIT-green)

An AI-powered Resume Analyzer that evaluates resumes for **Applicant Tracking Systems (ATS)** using NLP techniques, resume structure analysis, job description matching, and intelligent skill gap detection.

The system helps job seekers optimize their resumes before applying by providing an ATS score, missing skills, action verb analysis, and personalized improvement suggestions.

---

## ⭐ Key Highlights

- AI-powered ATS Resume Analyzer
- ⚡ Modern FastAPI + Streamlit Architecture
- NLP-based Resume Analysis using spaCy
- Job Description Matching
- Resume History Dashboard
- 📥 Export Resume Analysis History as CSV
- Supabase Integration

## 📚 Table of Contents

- [✨ Features](#-features)
- [🚀 Why This Project?](#-why-this-project)
- [🛠 Tech Stack](#-tech-stack)
- [📁 Project Structure](#-project-structure)
- [⚙️ System Architecture](#️-system-architecture)
- [📸 Application Screenshots](#-application-screenshots)
- [🚀 Getting Started](#-getting-started)
- [🔌 API Endpoints](#-api-endpoints)
- [👨‍💻 Author](#-author)

## ✨ Features

- 📄 Upload Resume (PDF & DOCX)
- 🎯 ATS Compatibility Score
- 🧠 NLP Resume Analysis
- 📑 Job Description Matching
- ✅ Skill Match Analysis
- ❌ Missing Skills Detection
- 🚀 Action Verb Analysis
- 💡 AI-Powered Resume Suggestions
- 📊 Analysis History Dashboard
- 📥 Export Analysis History to CSV
- 🗑 Delete Individual or Complete History
- 🌙 Light / Dark Theme Support

---

## 🖼️ Preview

# 📸 Application Screenshots

## 🏠 Landing Page

![Landing Page](screenshots/01-landing-page.png)

---

## 📄 Resume Analyzer

![Resume Analyzer](screenshots/02-resume-analyzer.png)

---

## ⭐ Resume Quality Analysis

![Resume Quality](screenshots/03-resume-quality.png)

---

## 🎯 ATS Match Analysis

![ATS Match](screenshots/04-ats-match.png)

---

## 🎯 ATS Match Analysis

![ATS Match](screenshots/04-ats-match1.png)

---

## 📜 Analysis History Dashboard

![History Dashboard](screenshots/05-history-dashboard.png)

---

## 📊 Detailed Analysis Report

![Detailed Report](screenshots/06-analysis-details.png)

---

## 🚀 FastAPI Swagger Documentation

![Swagger API](screenshots/07-swagger-api.png)

---

## 🚀 Why This Project?

Recruiters often use **Applicant Tracking Systems (ATS)** to filter resumes before a human ever reads them.

This project helps candidates improve their resumes by:

- Increasing ATS compatibility
- Comparing resumes with Job Descriptions
- Identifying missing technical skills
- Improving resume wording using stronger action verbs
- Providing actionable recommendations before applying

---

## 📌 Current Status

✅ Landing Page Completed

✅ Resume Analysis

✅ ATS Scoring

✅ History Dashboard

✅ Export CSV

✅ Delete History

🚧 README Documentation (In Progress)

---

## 🛠 Tech Stack

### Frontend
- Streamlit
- HTML
- CSS

### Backend
- FastAPI
- REST APIs

### Artificial Intelligence & NLP
- spaCy
- Regular Expressions (Regex)

### Database
- Supabase

### Data Processing
- Pandas

### File Parsing
- PyPDF2
- python-docx

### Deployment & Development
- Uvicorn
- Git
- GitHub

---

## 📁 Project Structure

```text
AI-Resume-ATS-System/
│
├── backend/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── services/
│   ├── utils/
│   ├── main.py
│   └── routes.py
│
├── frontend/
│   ├── views/
│   │   ├── landing.py
│   │   ├── scorer.py
│   │   ├── history.py
│   │   └── components.py
│   │
│   ├── api.py
│   ├── streamlit_app.py
│   └── styles.py
│
├── resources/
│
├── requirements.txt
│
└── README.md
```

---

## ⚙️ System Architecture

```text
                 Resume (PDF/DOCX)
                         │
                         ▼
               Resume Parser
          (PyPDF2 / python-docx)
                         │
                         ▼
              Text Preprocessing
              (Cleaning + Regex)
                         │
                         ▼
               spaCy NLP Analysis
                         │
        ┌────────────────┼────────────────┐
        ▼                ▼                ▼
   ATS Scoring     Skill Matching    Resume Insights
        │                │                │
        └────────────────┼────────────────┘
                         ▼
              Recommendation Engine
                         │
                         ▼
            Analysis Report Generation
                         │
        ┌────────────────┴──────────────┐
        ▼                               ▼
   Streamlit Dashboard          Supabase History
```

---

## 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/Pratham1627/AI-Resume-ATS-System.git
```

```bash
cd AI-Resume-ATS-System
```

---

## 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

---

## 5. Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 6. Run Frontend

```bash
streamlit run frontend/streamlit_app.py
```

Frontend:

```
http://localhost:8501
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/v1/health` | Health check endpoint |
| POST | `/api/v1/analyze` | Analyze a resume and generate ATS insights |
| GET | `/api/v1/history` | Retrieve all resume analysis history |
| DELETE | `/api/v1/history/{analysis_id}` | Delete a specific analysis record |
| DELETE | `/api/v1/history` | Delete all analysis history |

---

### API Documentation

Once the backend is running, the interactive Swagger UI is available at:

```text
http://127.0.0.1:8000/docs
```

It allows you to test all API endpoints directly from the browser.

---

## 👨‍💻 Author

**Pratham Gupta**

- GitHub: https://github.com/Pratham1627
- LinkedIn: https://www.linkedin.com/in/pratham-gupta-dev01

If you found this project useful, consider giving it a ⭐ on GitHub!

---

## 📄 License

This project is intended for educational, learning, and portfolio purposes.

Feel free to fork and explore the project. Please provide appropriate attribution if you reuse substantial portions of the code.