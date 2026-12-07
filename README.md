# AI Resume Interviewer

### An AI-Powered Desktop Application for Resume Analysis and Mock Interview Evaluation

AI Resume Interviewer is a Python-based desktop application designed to help students, freshers, and job seekers analyse their resumes and prepare for job interviews.

The application combines resume skill analysis, role-based mock interviews, AI-powered answer evaluation, performance analytics, and PDF report generation in one platform.

## Features

- **Resume Analysis:** Upload a PDF resume and analyse skills relevant to the selected job role.
- **Skill Matching:** Identify detected skills, missing skills, and an estimated resume match percentage.
- **Role-Based Interviews:** Practise interviews for Python Developer, Data Analyst, and Web Developer roles.
- **Difficulty Levels:** Select Beginner, Intermediate, or Advanced interview difficulty.
- **AI-Powered Evaluation:** Use Google Gemini AI to evaluate interview answers and provide feedback.
- **Local Fallback Evaluation:** Continue evaluating answers using keyword-based scoring when the Gemini API is unavailable.
- **Personalised Feedback:** View strengths, areas for improvement, and sample answers.
- **Interview History:** Store previous interview records using SQLite.
- **Analytics Dashboard:** View interview performance statistics and charts.
- **PDF Report Generation:** Generate PDF reports containing interview evaluation results.

## Technologies Used

| Technology        | Purpose                            |
| ----------------- | ---------------------------------- |
| Python            | Core programming language          |
| CustomTkinter     | Desktop graphical user interface   |
| Tkinter           | GUI functionality and file dialogs |
| Google Gemini API | AI-based interview evaluation      |
| pypdf             | PDF text extraction                |
| SQLite            | Database management                |
| Matplotlib        | Data visualisation                 |
| ReportLab         | PDF report generation              |
| JSON              | Structured data handling           |

## Project Structure

```text
AI_Resume_Interviewer/
│
├── main.py
├── test_gemini.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/arjun-a-nair/AI-Resume-Interviewer
```

### 2. Open the project folder

```bash
cd AI-Resume-Interviewer
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Set your Gemini API key as an environment variable named:

```text
GEMINI_API_KEY
```

Do not hardcode your API key in the source code or upload it to GitHub.

### 5. Run the application

```bash
python main.py
```

## How the Application Works

1. Start the application.
2. Enter candidate details and select a job role and difficulty level.
3. Upload a PDF resume for skill analysis.
4. Start the mock interview and answer the questions.
5. Receive answer evaluations and personalised feedback.
6. View interview performance in the results section.
7. Explore previous interview records in the analytics dashboard.
8. Generate a PDF interview report.

## Future Enhancements

- NLP-based resume analysis.
- OCR support for scanned resumes.
- Voice-based mock interviews.
- Adaptive interview questions.
- More job roles and advanced performance analytics.

## Limitations

- Resume matching currently relies on predefined skill keywords.
- Scanned or image-only PDFs are not supported through OCR.
- Gemini AI evaluation requires internet connectivity and API availability.
- Local fallback evaluation uses keyword matching and is less advanced than AI evaluation.

## Author

**Arjun A Nair**

BTech / Computer Science and Engineering

## License

This project is available for educational and learning purposes.
