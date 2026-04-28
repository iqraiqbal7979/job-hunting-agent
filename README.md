# CareerPrep Job-Hunting Agent

A file-driven AI agent that helps students manage their complete job application workflow.

## What This Agent Does

- Reads job posters and extracts required skills
- Reads your resume and identifies your current skills
- Compares job requirements vs your profile and generates a match score
- Creates a resume quality score with specific feedback
- Generates tailored resume improvement suggestions
- Creates an interview question bank from your knowledge base
- Builds a personalized week-by-week preparation plan
- Tracks all your job applications with status updates
- Generates smart reminders for interviews and follow-ups

## Folder Structure

```
job-hunting-agent/
├── app.py                  # Main agent code
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── reflection.md           # Project reflection
├── input_jobs/             # Add job posters here (.txt)
│   ├── job_poster_01.txt
│   └── job_poster_02.txt
├── input_resumes/          # Add your resume here (.txt)
│   └── my_resume.txt
├── input_kb/               # Add course notes/slides here (.txt)
│   ├── interview_preparation_notes.txt
│   └── job_fair_slides_notes.txt
├── outputs/                # Generated reports (auto-created)
│   ├── job_analysis_report.txt
│   ├── skill_gap_report.txt
│   ├── tailored_resume_suggestions.txt
│   ├── interview_questions.txt
│   ├── preparation_plan.txt
│   └── final_agent_report.txt
├── tracker/                # Application tracker (auto-created)
│   ├── applications.csv
│   └── reminders.txt
└── samples/                # Sample files for reference
    ├── sample_job_poster.txt
    ├── sample_resume.txt
    └── sample_kb.txt
```

## How to Run

### Step 1: Install Python
Make sure Python 3.8 or higher is installed.
```bash
python --version
```

### Step 2: Clone or Download the Repository
```bash
git clone https://github.com/YOUR_USERNAME/job-hunting-agent.git
cd job-hunting-agent
```

### Step 3: Add Your Input Files

**Job Posters** → Put in `input_jobs/` folder as `.txt` files
- Copy job descriptions from LinkedIn, Rozee.pk, or WhatsApp posters
- Save each as `job_poster_01.txt`, `job_poster_02.txt`, etc.

**Resume** → Put in `input_resumes/` folder as `my_resume.txt`
- Paste your resume content as plain text
- Or use the sample resume provided

**Knowledge Base** → Put in `input_kb/` folder as `.txt` files
- Copy your course slides/notes
- Add interview preparation notes
- Add job fair slides content

### Step 4: Run the Agent
```bash
python app.py
```

### Step 5: Choose from Menu
```
MAIN MENU
1. Run Full Agent (All Features)
2. View Application Dashboard
3. Add New Job Application
4. View Reminders Only
5. Exit
```

Choose option 1 for the first run to generate all reports.

### Step 6: View Your Reports
All generated files are saved in `outputs/` and `tracker/` folders.

## Unique Features

1. **Menu-based interface** - Navigate different features easily
2. **Resume Quality Score** - Get a score out of 100 with specific feedback
3. **Personalized Preparation Plan** - Week-by-week study plan based on your gaps
4. **Application Dashboard** - Visual summary of all application statuses
5. **Smart Reminders** - Urgency levels: URGENT, THIS WEEK, UPCOMING, GENERAL
6. **Interactive Tracker Entry** - Add new applications without editing CSV manually
7. **Match Score Status** - EXCELLENT / GOOD / MODERATE / NEEDS WORK based on score

## Requirements

No external packages required. Uses Python standard library only:
- `os` - File and folder operations
- `csv` - Reading and writing tracker CSV
- `datetime` - Date handling for reminders

## Sample Files

Sample input files are provided in the `samples/` folder to help you understand the expected format.

## Notes

- All input files must be `.txt` format for the basic version
- The agent creates the `outputs/` and `tracker/` folders automatically
- Run the agent again anytime to update reports with new job posters
- Keep your `applications.csv` updated for accurate reminders

## Author

Student Name: [Your Name]  
Roll Number: [Your Roll Number]  
Section: [Your Section]  
Course: Agentic AI Lab  
