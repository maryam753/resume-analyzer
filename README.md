# AI Resume Analyzer 📄🤖

An AI-powered web application that analyzes resumes and provides actionable feedback using Google's Gemini API. Upload your CV and get an instant ATS score, skill gap analysis, and AI-generated improvement suggestions.

## ✨ Features

- 📊 **ATS Score** — Get a score out of 100 with a detailed reason
- ✅ **Skills Gap Analysis** — See which skills are found in your CV and which are missing
- 🎯 **Job Description Matching** — Optionally paste a job description to compare your CV against specific requirements
- 💡 **AI Suggestions** — Get actionable tips to improve your resume
- 📋 **Analysis History** — All past analyses are saved and viewable anytime

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **AI:** Google Gemini API (`gemini-2.5-flash`)
- **Database:** SQLite
- **Frontend:** HTML, Bootstrap 5
- **PDF Parsing:** pdfplumber

## 📂 Project Structure

```
resume_analyzer/
├── app.py              # Flask routes
├── gemini_helper.py    # Gemini API calls (score, skills, suggestions)
├── pdf_parser.py        # PDF text extraction
├── database.py          # SQLite history (init, save, fetch)
├── templates/
│   ├── index.html       # Upload page
│   ├── result.html       # Analysis results dashboard
│   └── history.html      # Past analyses
├── static/
├── uploads/              # Uploaded resumes (not tracked)
├── .env                  # API keys (not tracked)
└── requirements.txt
```

## 🚀 How It Works

1. Upload your resume (PDF)
2. Optionally paste a job description to match against
3. AI analyzes your CV and returns:
   - ATS score with reasoning
   - Found vs missing skills
   - Improvement suggestions
4. View your full analysis history anytime

## ⚙️ Setup

```bash
# Clone the repo
git clone https://github.com/maryam753/resume-analyzer.git
cd resume-analyzer

# Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

# Install dependencies
pip install flask pdfplumber google-genai python-dotenv

# Add your Gemini API key to .env
GEMINI_API_KEY=your_key_here

# Run the app
python app.py
```

Visit `http://127.0.0.1:5000` in your browser.

## 👩‍💻 Author

**Maryam Arif**
Backend Developer | [GitHub](https://github.com/maryam753) | [LinkedIn](https://linkedin.com/in/maryamarif1998)
