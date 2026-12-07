
import tkinter as tk
from tkinter import messagebox
import random
import re
import sqlite3
from datetime import datetime
import os
from tkinter import filedialog
from pypdf import PdfReader
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from xml.sax.saxutils import escape
import customtkinter as ctk
import json
import os
from google import genai


# ---------------- QUESTION BANK ----------------

question_bank = {

    "Python Developer": {

        "Beginner": [
            "What is Python and what are its main features?",
            "What is the difference between a list and a tuple?",
            "What are Python dictionaries?",
            "What is the difference between == and is?",
            "What are functions in Python?",
            "What is the purpose of indentation in Python?",
            "What are Python modules and packages?"
        ],

        "Intermediate": [
            "Explain the difference between shallow copy and deep copy.",
            "What are decorators in Python?",
            "What is exception handling?",
            "Explain the concept of inheritance in Python.",
            "What are lambda functions?",
            "What is the difference between append() and extend()?",
            "Explain list comprehension with an example."
        ],

        "Advanced": [
            "Explain Python memory management and garbage collection.",
            "What are generators and how do they work?",
            "Explain multithreading and multiprocessing in Python.",
            "What is the Global Interpreter Lock (GIL)?",
            "How does Python handle memory allocation?",
            "Explain the concept of asynchronous programming in Python."
        ]
    },

    "Data Analyst": {

        "Beginner": [
            "What is data analysis?",
            "What is the difference between structured and unstructured data?",
            "What is Microsoft Excel used for in data analysis?",
            "What is a primary key in a database?",
            "What is SQL?",
            "What is data cleaning?",
            "What is a dashboard?"
        ],

        "Intermediate": [
            "What is the difference between WHERE and HAVING in SQL?",
            "Explain the different types of SQL joins.",
            "What is the difference between Pandas Series and DataFrame?",
            "How do you handle missing values in a dataset?",
            "What is data visualization?",
            "Explain the difference between mean, median and mode.",
            "What is the purpose of GROUP BY in SQL?"
        ],

        "Advanced": [
            "How would you identify and handle outliers in a dataset?",
            "Explain correlation versus causation.",
            "How would you optimize a slow SQL query?",
            "What is hypothesis testing?",
            "Explain normalization in database design.",
            "How would you analyse a dataset containing millions of records?"
        ]
    },

    "Web Developer": {

        "Beginner": [
            "What is HTML?",
            "What is CSS used for?",
            "What is JavaScript?",
            "What is the difference between frontend and backend development?",
            "What are HTML tags and attributes?",
            "What is responsive web design?",
            "What is the purpose of a web browser?"
        ],

        "Intermediate": [
            "Explain the CSS box model.",
            "What is the difference between Flexbox and Grid?",
            "What is DOM manipulation?",
            "What are JavaScript promises?",
            "What is the difference between let, const and var?",
            "What is an API in web development?",
            "Explain the concept of event bubbling."
        ],

        "Advanced": [
            "Explain how asynchronous JavaScript works.",
            "What is the difference between REST and GraphQL?",
            "How does browser rendering work?",
            "What is cross-origin resource sharing (CORS)?",
            "Explain web application security vulnerabilities.",
            "How would you optimize the performance of a large web application?"
        ]
    }
}


# ---------------- ANSWER KEYWORDS ----------------

answer_keywords = {
    "Python Developer": [
        ["programming language", "interpreted", "readable", "syntax"],
        ["list", "tuple", "mutable", "immutable"],
        ["function", "def", "reusable", "parameter"],
        ["class", "object", "inheritance", "polymorphism"],
        ["==", "is", "value", "identity"]
    ],

    "Data Analyst": [
        ["data", "analysis", "insights", "decision"],
        ["list", "dataframe", "rows", "columns"],
        ["database", "query", "retrieve", "sql"],
        ["missing values", "duplicates", "cleaning", "accuracy"],
        ["mean", "median", "mode", "average"]
    ],

    "Web Developer": [
        ["hypertext", "markup", "structure", "webpage"],
        ["html", "css", "structure", "styling"],
        ["javascript", "interactive", "dynamic", "web"],
        ["responsive", "screen", "device", "layout"],
        ["frontend", "backend", "server", "client"]
    ]
}

# ---------------- REFERENCE ANSWERS ----------------

reference_answers = {
    "Python Developer": [
        "Python is a high-level interpreted programming language known for its simple and readable syntax.",
        "A list is mutable, meaning its elements can be changed. A tuple is immutable and cannot be modified after creation.",
        "Functions are reusable blocks of code defined using def. They can accept parameters and return values.",
        "Object-oriented programming uses classes and objects. Its concepts include inheritance and polymorphism.",
        "The == operator compares values, whereas the is operator checks whether two variables refer to the same object."
    ],

    "Data Analyst": [
        "Data analysis is the process of examining and interpreting data to identify patterns, generate insights and support decisions.",
        "A list is a Python collection, whereas a DataFrame is a tabular data structure with rows and columns, commonly used in Pandas.",
        "SQL is a language used to query databases, retrieve records and manage data.",
        "Data cleaning involves handling missing values, removing duplicates and correcting errors to improve data quality.",
        "Mean is the average, median is the middle value, and mode is the most frequently occurring value."
    ],

    "Web Developer": [
        "HTML stands for HyperText Markup Language. It defines the structure and content of a webpage.",
        "HTML defines the structure of a webpage, while CSS controls its appearance, styling and layout.",
        "JavaScript is a programming language used to make web pages interactive and dynamic.",
        "Responsive web design makes a website adapt its layout to different screen sizes and devices.",
        "Frontend development handles the client-side interface, while backend development manages server-side operations and data."
    ]
}

resume_skill_keywords = {
    "Python Developer": [
        "Python", "SQL", "OOP", "Git",
        "Flask", "Django", "NumPy", "Pandas"
    ],

    "Data Analyst": [
        "Python", "SQL", "Excel", "Power BI",
        "Tableau", "Pandas", "NumPy", "Statistics"
    ],

    "Web Developer": [
        "HTML", "CSS", "JavaScript", "React",
        "Node.js", "Bootstrap", "Git"
    ]
}

# ---------------- MAIN WINDOW ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("AI Resume Interviewer")
root.geometry("1100x750")
root.minsize(950, 650)
root.resizable(True, True)

DARK_BLUE = "#111827"
BLUE = "#2563EB"
WHITE = "#F9FAFB"
GREY = "#9CA3AF"
GREEN = "#22C55E"
LIGHT_BG = "#1F2937"

CARD_BG = "#1F2937"
SIDEBAR_BG = "#111827"
TEXT_COLOR = "#F9FAFB"

# Candidate information
candidate_name = ""
selected_role = ""
selected_difficulty = ""
candidate_skills = ""

questions = []
answers = []
current_question = 0
answer_box = None

resume_file_path = ""
resume_text = ""
detected_skills = []
missing_skills = []
resume_match_score = 0


# ---------------- DATABASE SETUP ----------------

DATABASE_NAME = "interview_database.db"


def create_database():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    # Candidate information
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            candidate_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            job_role TEXT NOT NULL,
            skills TEXT,
            difficulty TEXT
        )
    """)

    # Interview information
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interviews (
            interview_id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_id INTEGER,
            interview_date TEXT,
            overall_score REAL,
            performance TEXT,
            FOREIGN KEY (candidate_id)
                REFERENCES candidates(candidate_id)
        )
    """)

    # Individual question and answer information
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interview_answers (
            answer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            interview_id INTEGER,
            question TEXT,
            answer TEXT,
            score REAL,
            keyword_score REAL,
            similarity_score REAL,
            FOREIGN KEY (interview_id)
                REFERENCES interviews(interview_id)
        )
    """)

    conn.commit()
    conn.close()


# ---------------- SCREEN MANAGEMENT ----------------


def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(fg_color=DARK_BLUE)


def create_screen_title(title, subtitle=""):
    tk.Label(
        root,
        text=title,
        font=("Arial", 25, "bold"),
        bg=DARK_BLUE,
        fg=WHITE
    ).pack(pady=(25, 8))

    if subtitle:
        tk.Label(
            root,
            text=subtitle,
            font=("Arial", 12),
            bg=DARK_BLUE,
            fg=GREY
        ).pack(pady=(0, 20))


# ---------------- HOME SCREEN ----------------


def home_screen():
    clear_screen()

    # Main layout
    main_frame = ctk.CTkFrame(
        root,
        fg_color="#111827",
        corner_radius=0
    )
    main_frame.pack(fill="both", expand=True)

    # Sidebar
    sidebar = ctk.CTkFrame(
        main_frame,
        width=230,
        fg_color="#0B1220",
        corner_radius=0
    )
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    ctk.CTkLabel(
        sidebar,
        text="AI INTERVIEWER",
        font=("Arial", 21, "bold"),
        text_color="#60A5FA"
    ).pack(pady=(35, 8))

    ctk.CTkLabel(
        sidebar,
        text="RESUME & CAREER",
        font=("Arial", 11),
        text_color="#9CA3AF"
    ).pack(pady=(0, 40))

    ctk.CTkButton(
        sidebar,
        text="⌂   Dashboard",
        height=45,
        fg_color="#2563EB",
        hover_color="#1D4ED8",
        font=("Arial", 14, "bold"),
        command=home_screen
    ).pack(fill="x", padx=18, pady=8)

    ctk.CTkButton(
        sidebar,
        text="▣   Analytics",
        height=45,
        fg_color="transparent",
        hover_color="#1F2937",
        text_color="#D1D5DB",
        anchor="w",
        font=("Arial", 14),
        command=analytics_screen
    ).pack(fill="x", padx=18, pady=8)

    ctk.CTkButton(
        sidebar,
        text="✕   Exit Application",
        height=45,
        fg_color="#7F1D1D",
        hover_color="#991B1B",
        font=("Arial", 14),
        command=root.destroy
    ).pack(side="bottom", fill="x", padx=18, pady=25)

    # Main content area
    content = ctk.CTkFrame(
        main_frame,
        fg_color="#111827",
        corner_radius=0
    )
    content.pack(side="left", fill="both", expand=True, padx=35, pady=30)

    # Welcome section
    ctk.CTkLabel(
        content,
        text="Welcome to AI Resume Interviewer",
        font=("Arial", 29, "bold"),
        text_color="#F9FAFB"
    ).pack(anchor="w", pady=(15, 5))

    ctk.CTkLabel(
        content,
        text="Prepare smarter. Practise better. Perform confidently.",
        font=("Arial", 14),
        text_color="#9CA3AF"
    ).pack(anchor="w", pady=(0, 35))

    # Main interview card
    interview_card = ctk.CTkFrame(
        content,
        fg_color="#1E3A8A",
        corner_radius=18,
        height=220
    )
    interview_card.pack(fill="x", pady=12)
    interview_card.pack_propagate(False)

    ctk.CTkLabel(
        interview_card,
        text="START YOUR MOCK INTERVIEW",
        font=("Arial", 21, "bold"),
        text_color="#FFFFFF"
    ).pack(anchor="w", padx=25, pady=(25, 8))

    ctk.CTkLabel(
        interview_card,
        text="Upload your resume, select a job role and test your skills\nwith a personalized mock interview.",
        font=("Arial", 14),
        text_color="#DBEAFE",
        justify="left"
    ).pack(anchor="w", padx=25, pady=5)

    ctk.CTkButton(
        interview_card,
        text="Start Interview  →",
        width=190,
        height=42,
        fg_color="#60A5FA",
        hover_color="#3B82F6",
        text_color="#111827",
        font=("Arial", 14, "bold"),
        command=setup_screen
    ).pack(anchor="w", padx=25, pady=18)

    # Analytics card
    analytics_card = ctk.CTkFrame(
        content,
        fg_color="#1F2937",
        corner_radius=18,
        height=155
    )
    analytics_card.pack(fill="x", pady=15)
    analytics_card.pack_propagate(False)

    ctk.CTkLabel(
        analytics_card,
        text="PERFORMANCE ANALYTICS",
        font=("Arial", 19, "bold"),
        text_color="#F9FAFB"
    ).pack(anchor="w", padx=25, pady=(22, 5))

    ctk.CTkLabel(
        analytics_card,
        text="Track your interview scores and monitor your progress.",
        font=("Arial", 13),
        text_color="#9CA3AF"
    ).pack(anchor="w", padx=25, pady=5)

    ctk.CTkButton(
        analytics_card,
        text="View Analytics",
        width=160,
        height=38,
        fg_color="#374151",
        hover_color="#4B5563",
        command=analytics_screen
    ).pack(anchor="w", padx=25, pady=12)

    # Footer
    ctk.CTkLabel(
        content,
        text="AI-powered interview preparation platform",
        font=("Arial", 11),
        text_color="#6B7280"
    ).pack(side="bottom", pady=12)


# ---------------- SETUP SCREEN ----------------

def setup_screen():
    clear_screen()
    root.configure(bg="#111827")

    create_screen_title(
        "INTERVIEW SETUP",
        "Enter your details to personalize your interview"
    )

    # Main setup card
    card = tk.Frame(
        root,
        bg="#1F2937",
        padx=45,
        pady=25,
        highlightthickness=1,
        highlightbackground="#374151"
    )
    card.pack(pady=15)

    def create_label(text):
        tk.Label(
            card,
            text=text,
            font=("Arial", 11, "bold"),
            bg="#1F2937",
            fg="#F9FAFB"
        ).pack(anchor="w", pady=(8, 4))

    def create_entry():
        entry = tk.Entry(
            card,
            font=("Arial", 12),
            width=38,
            bg="#374151",
            fg="#FFFFFF",
            insertbackground="#FFFFFF",
            relief="flat",
            bd=0
        )
        entry.pack(fill="x", pady=(3, 10), ipady=8)
        return entry

    def create_dropdown(variable, options):
        dropdown = tk.OptionMenu(
            card,
            variable,
            *options
        )

        dropdown.configure(
            font=("Arial", 11),
            bg="#374151",
            fg="#FFFFFF",
            activebackground="#4B5563",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            highlightthickness=0,
            width=35,
            anchor="w"
        )

        dropdown["menu"].configure(
            bg="#374151",
            fg="#FFFFFF",
            activebackground="#2563EB",
            activeforeground="#FFFFFF",
            font=("Arial", 10),
            relief="flat"
        )

        dropdown.pack(fill="x", pady=(3, 10), ipady=4)
        return dropdown

    # Candidate name
    create_label("CANDIDATE NAME")
    name_entry = create_entry()

    # Job role
    create_label("PREFERRED JOB ROLE")

    role_var = tk.StringVar(value="Python Developer")

    create_dropdown(
        role_var,
        ["Python Developer", "Data Analyst", "Web Developer"]
    )

    # Technical skills
    create_label("TECHNICAL SKILLS")
    skills_entry = create_entry()

    # Difficulty
    create_label("INTERVIEW DIFFICULTY")

    difficulty_var = tk.StringVar(value="Beginner")

    create_dropdown(
        difficulty_var,
        ["Beginner", "Intermediate", "Advanced"]
    )

    # Start interview function
    def start():
        global candidate_name, selected_role
        global selected_difficulty, candidate_skills
        global questions, answers, current_question

        global resume_file_path, resume_text
        global detected_skills, missing_skills
        global resume_match_score

        candidate_name = name_entry.get().strip()
        candidate_skills = skills_entry.get().strip()
        selected_role = role_var.get()
        selected_difficulty = difficulty_var.get()

        if not candidate_name or not candidate_skills:
            messagebox.showwarning(
                "Missing Details",
                "Please enter your name and skills."
            )
            return

        # Reset previous interview and resume data
        resume_file_path = ""
        resume_text = ""
        detected_skills = []
        missing_skills = []
        resume_match_score = 0

        available_questions = question_bank[selected_role][selected_difficulty]

        questions = random.sample(
            available_questions,
            min(5, len(available_questions))
        )

        answers = []
        current_question = 0

        resume_screen()

    # Start button
    tk.Button(
        card,
        text="START MOCK INTERVIEW  →",
        font=("Arial", 11, "bold"),
        bg="#2563EB",
        fg="#FFFFFF",
        activebackground="#1D4ED8",
        activeforeground="#FFFFFF",
        width=30,
        height=2,
        relief="flat",
        cursor="hand2",
        command=start
    ).pack(pady=(20, 5))

    # Back button
    tk.Button(
        root,
        text="← BACK TO HOME",
        font=("Arial", 10, "bold"),
        bg="#374151",
        fg="#FFFFFF",
        activebackground="#4B5563",
        activeforeground="#FFFFFF",
        relief="flat",
        cursor="hand2",
        command=home_screen,
        padx=20,
        pady=9
    ).pack(pady=10)


def resume_screen():
    clear_screen()

    main_frame = ctk.CTkFrame(
        root,
        fg_color="#111827",
        corner_radius=0
    )
    main_frame.pack(fill="both", expand=True)

    # Heading
    ctk.CTkLabel(
        main_frame,
        text="RESUME ANALYSIS",
        font=("Arial", 28, "bold"),
        text_color="#F9FAFB"
    ).pack(pady=(25, 5))

    ctk.CTkLabel(
        main_frame,
        text="Analyse your resume and identify skills relevant to your selected role.",
        font=("Arial", 12),
        text_color="#9CA3AF"
    ).pack(pady=(0, 15))

    # Main card
    card = ctk.CTkFrame(
        main_frame,
        fg_color="#1F2937",
        corner_radius=18,
        width=750,
        height=480
    )
    card.pack(padx=30, pady=10)
    card.pack_propagate(False)

    # Selected role
    ctk.CTkLabel(
        card,
        text="SELECTED JOB ROLE",
        font=("Arial", 11, "bold"),
        text_color="#60A5FA"
    ).pack(pady=(18, 3))

    ctk.CTkLabel(
        card,
        text=selected_role,
        font=("Arial", 21, "bold"),
        text_color="#F9FAFB"
    ).pack(pady=3)

    # Upload button
    ctk.CTkButton(
        card,
        text="Upload Resume (PDF)",
        width=220,
        height=40,
        font=("Arial", 12, "bold"),
        fg_color="#2563EB",
        hover_color="#1D4ED8",
        command=upload_resume
    ).pack(pady=10)

    # Upload status
    if resume_file_path:
        status_text = "✓ Resume uploaded successfully!"
        status_color = "#22C55E"
    else:
        status_text = "No resume uploaded yet."
        status_color = "#9CA3AF"

    ctk.CTkLabel(
        card,
        text=status_text,
        font=("Arial", 11),
        text_color=status_color
    ).pack(pady=3)

    # --------------------------------
    # SKILL ANALYSIS
    # --------------------------------

    if resume_file_path:

        ctk.CTkLabel(
            card,
            text=f"RESUME MATCH SCORE: {resume_match_score}%",
            font=("Arial", 17, "bold"),
            text_color="#60A5FA"
        ).pack(pady=(12, 5))

        # Progress bar
        progress = ctk.CTkProgressBar(
            card,
            width=480,
            height=13,
            progress_color="#22C55E",
            fg_color="#374151"
        )
        progress.pack(pady=5)

        progress.set(
            max(0, min(100, resume_match_score)) / 100
        )

        # Skill columns
        skills_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        skills_frame.pack(fill="x", padx=20, pady=12)

        # Detected skills
        detected_frame = ctk.CTkFrame(
            skills_frame,
            fg_color="#263B35",
            corner_radius=10
        )
        detected_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=7
        )

        ctk.CTkLabel(
            detected_frame,
            text="✓ DETECTED SKILLS",
            font=("Arial", 11, "bold"),
            text_color="#22C55E"
        ).pack(pady=(10, 5))

        detected_text = (
            ", ".join(detected_skills)
            if detected_skills else "No matching skills detected"
        )

        ctk.CTkLabel(
            detected_frame,
            text=detected_text,
            font=("Arial", 10),
            text_color="#F9FAFB",
            wraplength=260
        ).pack(padx=10, pady=(3, 12))

        # Missing skills
        missing_frame = ctk.CTkFrame(
            skills_frame,
            fg_color="#422B2B",
            corner_radius=10
        )
        missing_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=7
        )

        ctk.CTkLabel(
            missing_frame,
            text="! SKILLS TO DEVELOP",
            font=("Arial", 11, "bold"),
            text_color="#F59E0B"
        ).pack(pady=(10, 5))

        missing_text = (
            ", ".join(missing_skills)
            if missing_skills else "No missing skills!"
        )

        ctk.CTkLabel(
            missing_frame,
            text=missing_text,
            font=("Arial", 10),
            text_color="#F9FAFB",
            wraplength=260
        ).pack(padx=10, pady=(3, 12))

    else:
        ctk.CTkLabel(
            card,
            text="Upload your resume to view skill analysis.",
            font=("Arial", 11),
            text_color="#9CA3AF"
        ).pack(pady=20)

    # Start interview
    ctk.CTkButton(
        card,
        text="START MOCK INTERVIEW",
        width=230,
        height=42,
        font=("Arial", 13, "bold"),
        fg_color="#16A34A",
        hover_color="#15803D",
        command=interview_screen
    ).pack(pady=10)

    # Back navigation
    ctk.CTkButton(
        main_frame,
        text="← Back to Home",
        width=150,
        height=35,
        fg_color="#374151",
        hover_color="#4B5563",
        command=home_screen
    ).pack(pady=10)


# ---------------- INTERVIEW SCREEN ----------------

def interview_screen():
    global answer_box

    clear_screen()

    create_screen_title(
        "MOCK INTERVIEW",
        f"{selected_role}  |  {selected_difficulty} Level"
    )

    card = tk.Frame(
        root,
        bg=CARD_BG,
        padx=40,
        pady=30
    )
    card.pack(padx=55, pady=20, fill="x")

    tk.Label(
        card,
        text=f"QUESTION {current_question + 1} OF {len(questions)}",
        font=("Arial", 12, "bold"),
        bg=CARD_BG,
        fg="#60A5FA"
    ).pack(anchor="w", pady=10)

    # Question progress
    progress = (current_question + 1) / len(questions)

    tk.Label(
        card,
        text=f"Progress: {int(progress * 100)}%",
        font=("Arial", 10),
        bg=CARD_BG,
        fg=GREY
    ).pack(anchor="w")

    tk.Label(
        card,
        text=questions[current_question],
        font=("Arial", 17, "bold"),
        bg=CARD_BG,
        fg=WHITE,
        wraplength=750,
        justify="left"
    ).pack(anchor="w", pady=25)

    tk.Label(
        card,
        text="YOUR ANSWER",
        font=("Arial", 11, "bold"),
        bg=CARD_BG,
        fg=GREY
    ).pack(anchor="w")

    answer_box = tk.Text(
        card,
        height=9,
        width=80,
        font=("Arial", 11),
        bg="#374151",
        fg=WHITE,
        insertbackground=WHITE,
        wrap="word",
        relief="flat",
        padx=12,
        pady=12
    )
    answer_box.pack(pady=15, fill="x")

    tk.Button(
        root,
        text="SUBMIT & CONTINUE  →",
        font=("Arial", 12, "bold"),
        bg=BLUE,
        fg=WHITE,
        activebackground="#1D4ED8",
        width=25,
        height=2,
        relief="flat",
        command=next_question
    ).pack(pady=15)


# ---------------- NEXT QUESTION ----------------

def next_question():
    global current_question

    answer = answer_box.get("1.0", "end-1c").strip()

    if not answer:
        messagebox.showwarning(
            "Empty Answer",
            "Please enter an answer before continuing."
        )
        return

    answers.append(answer)

    if current_question < len(questions) - 1:
        current_question += 1
        interview_screen()
    else:
        messagebox.showinfo(
            "Interview Completed",
            "You have answered all the questions!"
        )
        results_screen()

# ---------------- HYBRID ANSWER EVALUATION ----------------


def ai_evaluate_interview(questions, answers):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise Exception("Gemini API key not found.")

    client = genai.Client(api_key=api_key)

    interview_data = []

    for i in range(len(questions)):
        interview_data.append({
            "question": questions[i],
            "answer": answers[i]
        })

    prompt = f"""
    You are an experienced technical interviewer.

    Job Role: {selected_role}
    Difficulty: {selected_difficulty}

    Evaluate all the following interview answers.

    Interview Data:
    {json.dumps(interview_data, indent=2)}

    Evaluate each answer based on:
    1. Technical correctness
    2. Relevance
    3. Completeness
    4. Clarity

    Return ONLY valid JSON in this format:

    {{
        "evaluations": [
            {{
                "score": 80,
                "correctness": "Assessment",
                "relevance": "Assessment",
                "strengths": ["Strength 1"],
                "improvements": ["Improvement 1"],
                "sample_answer": "Example answer"
            }}
        ]
    }}

    Rules:
    - Return exactly one evaluation for each question.
    - Keep the original question order.
    - Score each answer from 0 to 100.
    - Give 0 for an empty or irrelevant answer.
    - Accept technically correct answers with different wording.
    - Do not reward keyword stuffing.
    - Keep feedback concise.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    if not response or not response.text:
        raise Exception("Gemini returned an empty response.")

    result = json.loads(response.text)

    if not isinstance(result, dict):
        raise Exception("Invalid Gemini response format.")

    evaluations = result.get("evaluations")

    if not isinstance(evaluations, list):
        raise Exception("Evaluations are missing.")

    if len(evaluations) != len(questions):
        raise Exception("Incorrect number of AI evaluations.")

    required_fields = [
        "score",
        "correctness",
        "relevance",
        "strengths",
        "improvements",
        "sample_answer"
    ]

    for evaluation in evaluations:

        if not isinstance(evaluation, dict):
            raise Exception("Invalid evaluation entry.")

        for field in required_fields:
            if field not in evaluation:
                raise Exception(
                    f"Missing field in AI evaluation: {field}"
                )

        try:
            evaluation["score"] = max(
                0, min(100, float(evaluation["score"]))
            )
        except (ValueError, TypeError):
            raise Exception("Invalid AI evaluation score.")

        if not isinstance(evaluation["strengths"], list):
            raise Exception("Invalid strengths format.")

        if not isinstance(evaluation["improvements"], list):
            raise Exception("Invalid improvements format.")

    return evaluations


def evaluate_answers():

    scores = []

    stop_words = {
        "the", "is", "a", "an", "and", "or", "to",
        "of", "in", "for", "with", "it", "are",
        "this", "that", "be", "can", "used", "as",
        "what", "how", "why", "when", "which",
        "explain", "describe", "difference", "between",
        "would", "could", "should", "your", "their"
    }

    # --------------------------------
    # 1. TRY AI EVALUATION ONCE
    # --------------------------------

    ai_evaluations = None

    try:
        ai_evaluations = ai_evaluate_interview(
            questions, answers
        )

        print("AI evaluation successful!")

    except Exception as e:
        print("AI evaluation failed:", e)
        print("Using local evaluation instead.")

    # --------------------------------
    # 2. EVALUATE EACH ANSWER
    # --------------------------------

    for i in range(len(questions)):

        question = questions[i]
        answer = answers[i].strip().lower()

        question_words = set(
            re.findall(r"\b[a-z0-9]+\b", question.lower())
        ) - stop_words

        answer_words = set(
            re.findall(r"\b[a-z0-9]+\b", answer)
        ) - stop_words

        matched_keywords = list(
            question_words.intersection(answer_words)
        )

        if question_words:

            keyword_score = (
                len(matched_keywords) / len(question_words)
            ) * 100

            similarity_score = keyword_score

        else:
            keyword_score = 0
            similarity_score = 0

        local_score = (
            0.70 * keyword_score +
            0.30 * similarity_score
        )

        # --------------------------------
        # 3. SELECT AI OR LOCAL SCORE
        # --------------------------------

        ai_feedback = None
        ai_used = False

        if ai_evaluations is not None:

            ai_feedback = ai_evaluations[i]

            final_score = ai_feedback["score"]

            ai_used = True

        else:

            final_score = local_score

        # --------------------------------
        # 4. SAVE RESULTS
        # --------------------------------

        scores.append({

            "question": question,

            "score": round(final_score, 2),

            "keyword_score": round(keyword_score, 2),

            "similarity": round(similarity_score, 2),

            "matched": matched_keywords,

            "total": len(question_words),

            "local_score": round(local_score, 2),

            "ai_used": ai_used,

            "ai_feedback": ai_feedback

        })

    return scores


# ---------------- SAVE INTERVIEW DATA ----------------

def save_interview(evaluation, average_score, performance):

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    try:
        # Insert candidate details
        cursor.execute("""
            INSERT INTO candidates
            (name, job_role, skills, difficulty)
            VALUES (?, ?, ?, ?)
        """, (
            candidate_name,
            selected_role,
            candidate_skills,
            selected_difficulty
        ))

        candidate_id = cursor.lastrowid

        # Insert interview details
        interview_date = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        cursor.execute("""
            INSERT INTO interviews
            (candidate_id, interview_date,
             overall_score, performance)
            VALUES (?, ?, ?, ?)
        """, (
            candidate_id,
            interview_date,
            average_score,
            performance
        ))

        interview_id = cursor.lastrowid

        # Insert individual answers and scores
        for i, item in enumerate(evaluation):

            cursor.execute("""
                INSERT INTO interview_answers
                (interview_id, question, answer, score,
                 keyword_score, similarity_score)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                interview_id,
                item["question"],
                answers[i],
                item["score"],
                item["keyword_score"],
                item["similarity"]
            ))

        conn.commit()
        return True

    except sqlite3.Error as error:
        conn.rollback()
        messagebox.showerror(
            "Database Error",
            f"Unable to save interview results:\n{error}"
        )
        return False

    finally:
        conn.close()


def upload_resume():
    global resume_file_path, resume_text
    global detected_skills, missing_skills
    global resume_match_score

    file_path = filedialog.askopenfilename(
        title="Select Your Resume",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if not file_path:
        return

    try:
        # Check file extension
        if not file_path.lower().endswith(".pdf"):
            messagebox.showwarning(
                "Invalid File",
                "Please select a PDF file."
            )
            return

        # Extract PDF text
        reader = PdfReader(file_path)

        if reader.is_encrypted:
            messagebox.showwarning(
                "Protected PDF",
                "This PDF is password-protected. "
                "Please upload an unlocked PDF."
            )
            return

        extracted_text = ""

        for page in reader.pages:
            extracted_text += (page.extract_text() or "") + "\n"

        if not extracted_text.strip():
            messagebox.showwarning(
                "Resume Error",
                "No readable text found. Please upload "
                "a text-based PDF instead of a scanned image."
            )
            return

        # Analyse resume
        resume_words = extracted_text.lower()
        required_skills = resume_skill_keywords[selected_role]

        if not required_skills:
            messagebox.showerror(
                "Analysis Error",
                "No required skills are configured for this role."
            )
            return

        new_detected = []
        new_missing = []

        for skill in required_skills:
            pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

            if re.search(pattern, resume_words):
                new_detected.append(skill)
            else:
                new_missing.append(skill)

        # Calculate compatibility score
        match_score = round(
            (len(new_detected) / len(required_skills)) * 100,
            2
        )

        # Save results only after successful analysis
        resume_file_path = file_path
        resume_text = extracted_text
        detected_skills = new_detected
        missing_skills = new_missing
        resume_match_score = match_score

        # Display results
        messagebox.showinfo(
            "Resume Analysis Complete",
            f"File: {os.path.basename(file_path)}\n\n"
            f"Job Role: {selected_role}\n\n"
            f"Compatibility Score: {resume_match_score}%\n\n"
            f"Detected Skills:\n"
            f"{', '.join(detected_skills) or 'None'}\n\n"
            f"Missing Skills:\n"
            f"{', '.join(missing_skills) or 'None'}"
        )

    except Exception as error:
        messagebox.showerror(
            "Resume Analysis Error",
            f"Unable to analyse this PDF.\n\n{error}"
        )


def analytics_screen():
    clear_screen()
    root.configure(bg="#111827")

    # Retrieve interview history from SQLite
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT interview_id, interview_date,
               overall_score, performance
        FROM interviews
        ORDER BY interview_id ASC
    """)

    records = cursor.fetchall()
    conn.close()

    # Dashboard heading
    tk.Label(
        root,
        text="INTERVIEW ANALYTICS",
        font=("Arial", 24, "bold"),
        bg="#111827",
        fg="#F9FAFB"
    ).pack(pady=(20, 5))

    tk.Label(
        root,
        text="Track your interview progress and performance",
        font=("Arial", 11),
        bg="#111827",
        fg="#9CA3AF"
    ).pack(pady=(0, 15))

    # Handle empty history
    if not records:
        tk.Label(
            root,
            text="No interview records available yet.\n"
                 "Complete an interview to view your analytics.",
            font=("Arial", 12),
            bg="#111827",
            fg="#D1D5DB"
        ).pack(pady=50)

        tk.Button(
            root,
            text="BACK TO HOME",
            command=home_screen,
            bg="#2563EB",
            fg="white",
            padx=20,
            pady=10,
            relief="flat"
        ).pack(pady=15)

        return

    # Calculate statistics
    scores = [record[2] for record in records]

    total_interviews = len(scores)
    average_score = sum(scores) / total_interviews
    highest_score = max(scores)

    # Statistics cards
    stats_frame = tk.Frame(root, bg="#111827")
    stats_frame.pack(fill="x", padx=35, pady=15)

    statistics = [
        ("TOTAL INTERVIEWS", str(total_interviews), "#60A5FA"),
        ("AVERAGE SCORE", f"{average_score:.2f}%", "#A78BFA"),
        ("HIGHEST SCORE", f"{highest_score:.2f}%", "#22C55E")
    ]

    for title, value, color in statistics:
        card = tk.Frame(
            stats_frame,
            bg="#1F2937",
            padx=25,
            pady=15
        )
        card.pack(side="left", expand=True, fill="x", padx=8)

        tk.Label(
            card,
            text=title,
            font=("Arial", 10, "bold"),
            bg="#1F2937",
            fg="#9CA3AF"
        ).pack()

        tk.Label(
            card,
            text=value,
            font=("Arial", 23, "bold"),
            bg="#1F2937",
            fg=color
        ).pack(pady=5)

    # Chart section
    chart_frame = tk.Frame(
        root,
        bg="#1F2937",
        padx=15,
        pady=10
    )
    chart_frame.pack(fill="both", expand=True, padx=45, pady=10)

    figure = Figure(figsize=(8, 3.2), dpi=100)
    figure.patch.set_facecolor("#1F2937")

    chart = figure.add_subplot(111)
    chart.set_facecolor("#1F2937")

    interview_numbers = [
        f"#{record[0]}" for record in records
    ]

    bars = chart.bar(
        interview_numbers,
        scores,
        width=0.55,
        color="#3B82F6",
        edgecolor="#60A5FA"
    )

    chart.set_title(
        "Interview Performance History",
        color="white",
        fontsize=13,
        fontweight="bold",
        pad=12
    )

    chart.set_xlabel("Interview Number", color="#D1D5DB")
    chart.set_ylabel("Score (%)", color="#D1D5DB")
    chart.set_ylim(0, 110)

    chart.tick_params(axis="x", colors="#D1D5DB")
    chart.tick_params(axis="y", colors="#D1D5DB")

    chart.spines["bottom"].set_color("#4B5563")
    chart.spines["left"].set_color("#4B5563")
    chart.spines["top"].set_visible(False)
    chart.spines["right"].set_visible(False)

    chart.grid(axis="y", linestyle="--", alpha=0.2)

    for bar, score in zip(bars, scores):
        chart.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 2,
            f"{score:.1f}%",
            ha="center",
            color="white",
            fontsize=8
        )

    figure.tight_layout()

    chart_canvas = FigureCanvasTkAgg(
        figure,
        master=chart_frame
    )
    chart_canvas.draw()
    chart_canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )

    # Recent interview history
    tk.Label(
        root,
        text="RECENT INTERVIEW HISTORY",
        font=("Arial", 12, "bold"),
        bg="#111827",
        fg="#F9FAFB"
    ).pack(anchor="w", padx=50, pady=(8, 5))

    history_frame = tk.Frame(root, bg="#1F2937")
    history_frame.pack(fill="x", padx=45, pady=5)

    for record in records[-3:][::-1]:
        interview_id, date, score, performance = record

        tk.Label(
            history_frame,
            text=f"Interview #{interview_id}   |   "
                 f"{date}   |   Score: {score}%   |   {performance}",
            font=("Arial", 9),
            bg="#1F2937",
            fg="#D1D5DB",
            anchor="w",
            padx=12,
            pady=6
        ).pack(fill="x")

    # Back button
    tk.Button(
        root,
        text="← BACK TO HOME",
        font=("Arial", 10, "bold"),
        bg="#374151",
        fg="white",
        activebackground="#4B5563",
        activeforeground="white",
        command=home_screen,
        padx=20,
        pady=9,
        relief="flat"
    ).pack(pady=12)


def generate_report(evaluation, average_score, performance):

    # Ask the user where to save the PDF
    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        initialfile="Interview_Report.pdf",
        title="Save Interview Report"
    )

    if not file_path:
        return

    try:
        # Create PDF document
        pdf = SimpleDocTemplate(
            file_path,
            pagesize=A4,
            rightMargin=40,
            leftMargin=40,
            topMargin=40,
            bottomMargin=40
        )

        styles = getSampleStyleSheet()
        content = []

        # Custom heading style
        heading_style = ParagraphStyle(
            "CustomHeading",
            parent=styles["Heading1"],
            textColor=colors.HexColor("#17365D"),
            spaceAfter=15
        )

        # Title
        content.append(
            Paragraph("AI RESUME INTERVIEWER", heading_style)
        )

        content.append(
            Paragraph("Mock Interview Performance Report",
                      styles["Heading2"])
        )

        content.append(Spacer(1, 15))

        # Candidate details
        content.append(
            Paragraph("1. Candidate Information", styles["Heading2"])
        )

        candidate_data = [
            ["Candidate Name", escape(str(candidate_name))],
            ["Job Role", escape(str(selected_role))],
            ["Skills", escape(str(candidate_skills))],
            ["Difficulty Level", escape(str(selected_difficulty))]
        ]

        candidate_table = Table(
            candidate_data,
            colWidths=[150, 350]
        )

        candidate_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1),
             colors.HexColor("#D9EAF7")),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("PADDING", (0, 0), (-1, -1), 8)
        ]))

        content.append(candidate_table)
        content.append(Spacer(1, 20))

        # Resume analysis
        content.append(
            Paragraph("2. Resume Analysis", styles["Heading2"])
        )

        if resume_file_path:
            resume_data = [
                ["Resume File", escape(os.path.basename(resume_file_path))],
                ["Detected Skills", escape(", ".join(detected_skills) or "None")],
                ["Missing Skills", escape(", ".join(missing_skills) or "None")],
                ["Compatibility Score", f"{resume_match_score}%"]
            ]
        else:
            resume_data = [
                ["Resume Status", "No resume uploaded"]
            ]

        resume_table = Table(
            resume_data,
            colWidths=[150, 350]
        )

        resume_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1),
             colors.HexColor("#D9EAF7")),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("PADDING", (0, 0), (-1, -1), 8)
        ]))

        content.append(resume_table)
        content.append(Spacer(1, 20))

        # Overall interview performance
        content.append(
            Paragraph("3. Overall Interview Performance",
                      styles["Heading2"])
        )

        performance_data = [
            ["Overall Score", f"{average_score:.2f}%"],
            ["Performance Category", escape(str(performance))],
            ["Total Questions", str(len(evaluation))]
        ]

        performance_table = Table(
            performance_data,
            colWidths=[150, 350]
        )

        performance_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1),
             colors.HexColor("#D9EAF7")),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8)
        ]))

        content.append(performance_table)
        content.append(Spacer(1, 20))

        # Individual question evaluation
        content.append(
            Paragraph("4. Question-wise Evaluation",
                      styles["Heading2"])
        )

        question_data = [[
            "No.",
            "Question and Answer",
            "Final Score",
            "Keyword",
            "Similarity"
        ]]

        for i, item in enumerate(evaluation):

            question_text = escape(str(item["question"]))
            answer_text = escape(str(answers[i])).replace("\n", "<br/>")

            matched_text = escape(
                ", ".join(item["matched"]) or "None"
            )

            details = (
                f"<b>Question:</b> {question_text}<br/><br/>"
                f"<b>Answer:</b> {answer_text}<br/><br/>"
                f"<b>Matched Keywords:</b> {matched_text}"
            )

            question_data.append([
                str(i + 1),
                Paragraph(details, styles["BodyText"]),
                f'{item["score"]}%',
                f'{item["keyword_score"]}%',
                f'{item["similarity"]}%'
            ])

        question_table = Table(
            question_data,
            colWidths=[0.4 * inch, 3.4 * inch,
                       0.7 * inch, 0.7 * inch, 0.7 * inch],
            repeatRows=1
        )

        question_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#17365D")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("ALIGN", (0, 0), (0, -1), "CENTER"),
            ("ALIGN", (2, 0), (-1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 7)
        ]))

        content.append(question_table)

        # Build the PDF
        pdf.build(content)

        messagebox.showinfo(
            "Report Generated",
            f"Your interview report has been saved successfully!\n\n"
            f"Location: {file_path}"
        )

    except Exception as error:
        messagebox.showerror(
            "Report Error",
            f"Unable to generate report:\n{error}"
        )

# ---------------- RESULTS SCREEN ----------------

def results_screen():
    clear_screen()
    root.configure(bg="#111827")

    evaluation = evaluate_answers()

    total_score = sum(item["score"] for item in evaluation)
    average_score = round(total_score / len(evaluation), 2) if evaluation else 0

    if average_score >= 75:
        performance = "Excellent Performance!"
        suggestion = "You have a good understanding. Keep practising!"
        performance_color = "#22C55E"
    elif average_score >= 50:
        performance = "Good Effort!"
        suggestion = "Revise important concepts and improve your answers."
        performance_color = "#F59E0B"
    else:
        performance = "Needs Improvement"
        suggestion = "Focus on fundamentals and practise more questions."
        performance_color = "#EF4444"

    # Save results to database
    save_interview(evaluation, average_score, performance)

    # Main heading
    tk.Label(
        root,
        text="INTERVIEW PERFORMANCE",
        font=("Arial", 24, "bold"),
        bg="#111827",
        fg="#F9FAFB"
    ).pack(pady=(20, 5))

    tk.Label(
        root,
        text=f"Candidate: {candidate_name}  |  Role: {selected_role}",
        font=("Arial", 11),
        bg="#111827",
        fg="#9CA3AF"
    ).pack(pady=5)

    # Overall score card
    score_card = tk.Frame(
        root,
        bg="#1F2937",
        padx=35,
        pady=15
    )
    score_card.pack(fill="x", padx=50, pady=15)

    tk.Label(
        score_card,
        text="OVERALL INTERVIEW SCORE",
        font=("Arial", 11, "bold"),
        bg="#1F2937",
        fg="#9CA3AF"
    ).pack()

    tk.Label(
        score_card,
        text=f"{average_score}%",
        font=("Arial", 34, "bold"),
        bg="#1F2937",
        fg="#60A5FA"
    ).pack(pady=3)

    tk.Label(
        score_card,
        text=performance,
        font=("Arial", 14, "bold"),
        bg="#1F2937",
        fg=performance_color
    ).pack()


    # Visual performance progress bar

    progress_bg = tk.Frame(
        score_card,
        bg="#374151",
        height=14,
        width=400
    )
    progress_bg.pack(pady=(12, 5))
    progress_bg.pack_propagate(False)

    progress_fill = tk.Frame(
        progress_bg,
        bg=performance_color,
        height=14,
        width=int(400 * average_score / 100)
    )
    progress_fill.pack(side="left")


    # Improvement suggestion
    suggestion_card = tk.Frame(
        root,
        bg="#1F2937",
        padx=15,
        pady=10
    )
    suggestion_card.pack(fill="x", padx=50, pady=5)

    tk.Label(
        suggestion_card,
        text="PERSONALIZED IMPROVEMENT TIP",
        font=("Arial", 10, "bold"),
        bg="#1F2937",
        fg="#60A5FA"
    ).pack(anchor="w")

    tk.Label(
        suggestion_card,
        text=suggestion,
        font=("Arial", 10),
        bg="#1F2937",
        fg="#D1D5DB",
        wraplength=800,
        justify="left"
    ).pack(anchor="w", pady=5)

    # Question-wise results heading
    tk.Label(
        root,
        text="QUESTION-WISE EVALUATION",
        font=("Arial", 13, "bold"),
        bg="#111827",
        fg="#F9FAFB"
    ).pack(anchor="w", padx=55, pady=(12, 5))

    # Scrollable results area
    results_area = tk.Frame(root, bg="#111827")
    results_area.pack(fill="both", expand=True, padx=50, pady=5)

    result_canvas = tk.Canvas(
        results_area,
        bg="#111827",
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        results_area,
        orient="vertical",
        command=result_canvas.yview
    )

    inner_frame = tk.Frame(
        result_canvas,
        bg="#111827"
    )

    inner_frame.bind(
        "<Configure>",
        lambda e: result_canvas.configure(
            scrollregion=result_canvas.bbox("all")
        )
    )

    result_canvas.create_window(
        (0, 0),
        window=inner_frame,
        anchor="nw"
    )

    result_canvas.configure(yscrollcommand=scrollbar.set)

    result_canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")


    # --------------------------------
    # AI INTERVIEW INSIGHTS
    # --------------------------------

    insights_card = tk.Frame(
        inner_frame,
        bg="#1F2937",
        padx=18,
        pady=15
    )
    insights_card.pack(fill="x", pady=8)

    ai_used = any(item.get("ai_used", False) for item in evaluation)

    tk.Label(
        insights_card,
        text="AI INTERVIEW INSIGHTS" if ai_used
             else "PERSONALIZED INTERVIEW INSIGHTS",
        font=("Arial", 14, "bold"),
        bg="#1F2937",
        fg="#60A5FA"
    ).pack(anchor="w", pady=(0, 5))

    tk.Label(
        insights_card,
        text="Generated using Gemini AI" if ai_used
             else "Generated using local evaluation",
        font=("Arial", 9),
        bg="#1F2937",
        fg="#22C55E" if ai_used else "#F59E0B"
    ).pack(anchor="w", pady=(0, 12))

    strengths = []
    improvements = []

    for item in evaluation:

        feedback = item.get("ai_feedback")

        if feedback:
            strengths.extend(feedback.get("strengths", []))
            improvements.extend(feedback.get("improvements", []))

    # Remove duplicate suggestions
    strengths = list(dict.fromkeys(strengths))[:3]
    improvements = list(dict.fromkeys(improvements))[:3]

    # Local fallback insights
    if not strengths:
        if average_score >= 75:
            strengths = [
                "You demonstrated good overall interview performance.",
                "You showed a reasonable understanding of the questions."
            ]
        elif average_score >= 50:
            strengths = [
                "You attempted the interview questions.",
                "You have a foundation to build upon."
            ]
        else:
            strengths = [
                "You completed the interview and identified areas to improve."
            ]

    if not improvements:
        weakest = min(evaluation, key=lambda x: x["score"]) if evaluation else None

        improvements = [
            "Practise explaining technical concepts with examples.",
            "Improve the accuracy and completeness of your answers."
        ]

        if weakest:
            improvements.append(
                "Give extra attention to: " + weakest["question"]
            )

    # Display strengths
    tk.Label(
        insights_card,
        text="YOUR STRENGTHS",
        font=("Arial", 10, "bold"),
        bg="#1F2937",
        fg="#22C55E"
    ).pack(anchor="w", pady=(5, 3))

    for point in strengths:
        tk.Label(
            insights_card,
            text="• " + str(point),
            font=("Arial", 9),
            bg="#1F2937",
            fg="#D1D5DB",
            wraplength=800,
            justify="left"
        ).pack(anchor="w", pady=2)

    # Display improvements
    tk.Label(
        insights_card,
        text="AREAS TO IMPROVE",
        font=("Arial", 10, "bold"),
        bg="#1F2937",
        fg="#F59E0B"
    ).pack(anchor="w", pady=(12, 3))

    for point in improvements:
        tk.Label(
            insights_card,
            text="• " + str(point),
            font=("Arial", 9),
            bg="#1F2937",
            fg="#D1D5DB",
            wraplength=800,
            justify="left"
        ).pack(anchor="w", pady=2)

    # Show sample answer for the weakest question when AI is available
    if ai_used and evaluation:
        weakest = min(evaluation, key=lambda x: x["score"])
        feedback = weakest.get("ai_feedback") or {}
        sample = feedback.get("sample_answer", "")

        if sample:
            tk.Label(
                insights_card,
                text="SUGGESTED SAMPLE ANSWER",
                font=("Arial", 10, "bold"),
                bg="#1F2937",
                fg="#60A5FA"
            ).pack(anchor="w", pady=(12, 3))

            tk.Label(
                insights_card,
                text=str(sample),
                font=("Arial", 9),
                bg="#1F2937",
                fg="#D1D5DB",
                wraplength=800,
                justify="left"
            ).pack(anchor="w", pady=3)


    # Individual question cards
    for i, item in enumerate(evaluation):

        question_card = tk.Frame(
            inner_frame,
            bg="#1F2937",
            padx=15,
            pady=12
        )
        question_card.pack(fill="x", pady=6)

        tk.Label(
            question_card,
            text=f"QUESTION {i + 1}",
            font=("Arial", 10, "bold"),
            bg="#1F2937",
            fg="#60A5FA"
        ).pack(anchor="w")

        tk.Label(
            question_card,
            text=item["question"],
            font=("Arial", 10),
            bg="#1F2937",
            fg="#F9FAFB",
            wraplength=800,
            justify="left"
        ).pack(anchor="w", pady=5)

        tk.Label(
            question_card,
            text=f"Final Score: {item['score']}%",
            font=("Arial", 12, "bold"),
            bg="#1F2937",
            fg="#22C55E" if item["score"] >= 50 else "#EF4444"
        ).pack(anchor="w", pady=3)

        tk.Label(
            question_card,
            text=f"Keyword Score: {item['keyword_score']}%   |   "
                 f"Text Similarity: {item['similarity']}%",
            font=("Arial", 9),
            bg="#1F2937",
            fg="#9CA3AF"
        ).pack(anchor="w")

        matched = ", ".join(item.get("matched", [])) or "No keywords matched"

        tk.Label(
            question_card,
            text=f"Matched Keywords: {matched}",
            font=("Arial", 9),
            bg="#1F2937",
            fg="#D1D5DB",
            wraplength=800,
            justify="left"
        ).pack(anchor="w", pady=(4, 0))

    # Bottom navigation buttons
    button_frame = tk.Frame(root, bg="#111827")
    button_frame.pack(pady=12)

    tk.Button(
        button_frame,
        text="GENERATE PDF REPORT",
        font=("Arial", 10, "bold"),
        bg="#2563EB",
        fg="white",
        activebackground="#1D4ED8",
        activeforeground="white",
        command=lambda: generate_report(
            evaluation, average_score, performance
        ),
        padx=18,
        pady=10,
        relief="flat"
    ).pack(side="left", padx=10)

    tk.Button(
        button_frame,
        text="BACK TO HOME",
        font=("Arial", 10, "bold"),
        bg="#374151",
        fg="white",
        activebackground="#4B5563",
        activeforeground="white",
        command=home_screen,
        padx=18,
        pady=10,
        relief="flat"
    ).pack(side="left", padx=10)


# ---------------- RUN APPLICATION ----------------

# Create database and tables
create_database()

# Launch application
home_screen()
root.mainloop()
