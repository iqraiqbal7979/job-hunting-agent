"""
CareerPrep Job-Hunting Agent
=============================
A file-driven AI agent that helps students manage their job search workflow.
Features: Job analysis, skill gap detection, resume tailoring, interview prep,
application tracking, reminders, and a menu-based interface.

Author: Student Name
Course: Agentic AI
"""

import os
import csv
from datetime import datetime, date

# ===================== FOLDER PATHS =====================
JOB_DIR = "input_jobs"
RESUME_DIR = "input_resumes"
KB_DIR = "input_kb"
OUTPUT_DIR = "outputs"
TRACKER_DIR = "tracker"

# ===================== KEYWORD LIST =====================
KEYWORDS = [
    "python", "machine learning", "data preprocessing", "github", "git",
    "api", "prompt engineering", "sql", "communication", "problem solving",
    "oop", "database", "jupyter", "pandas", "numpy", "deep learning",
    "html", "css", "flask", "streamlit", "resume", "interview",
    "tensorflow", "keras", "scikit", "data science", "nlp", "computer vision",
    "rest api", "json", "object oriented", "version control", "linux",
    "teamwork", "leadership", "analytical", "documentation", "testing"
]

# ===================== SETUP =====================

def ensure_folders():
    """Create all required folders if they don't exist."""
    for folder in [JOB_DIR, RESUME_DIR, KB_DIR, OUTPUT_DIR, TRACKER_DIR]:
        os.makedirs(folder, exist_ok=True)

def print_banner():
    """Print a nice welcome banner."""
    print("=" * 55)
    print("   CareerPrep Job-Hunting Agent")
    print("   Helping You Land Your Dream Internship!")
    print("=" * 55)
    print()

# ===================== FILE READING =====================

def read_text_files(folder):
    """Read all .txt files from a folder and return combined text."""
    combined_text = ""
    file_names = []
    for filename in os.listdir(folder):
        if filename.lower().endswith(".txt"):
            path = os.path.join(folder, filename)
            with open(path, "r", encoding="utf-8") as f:
                combined_text += f"\n\n--- FILE: {filename} ---\n"
                combined_text += f.read()
            file_names.append(filename)
    return combined_text, file_names

def list_job_files():
    """Return list of job files for menu selection."""
    files = []
    for filename in os.listdir(JOB_DIR):
        if filename.lower().endswith(".txt"):
            files.append(filename)
    return files

# ===================== KEYWORD EXTRACTION =====================

def extract_keywords(text):
    """Extract known skill keywords from text."""
    text_lower = text.lower()
    found = []
    for keyword in KEYWORDS:
        if keyword in text_lower and keyword not in found:
            found.append(keyword)
    return found

def extract_job_title(text):
    """Try to extract job title from job poster."""
    lines = text.strip().split("\n")
    for line in lines:
        line = line.strip()
        if line.lower().startswith("job title:"):
            return line.split(":", 1)[1].strip()
        if line.lower().startswith("title:"):
            return line.split(":", 1)[1].strip()
    return "Unknown Role"

def extract_company(text):
    """Try to extract company name from job poster."""
    lines = text.strip().split("\n")
    for line in lines:
        line = line.strip()
        if line.lower().startswith("company:"):
            return line.split(":", 1)[1].strip()
    return "Unknown Company"

# ===================== SKILL MATCHING =====================

def compare_skills(job_skills, resume_skills):
    """Compare job requirements against resume skills."""
    matched = [s for s in job_skills if s in resume_skills]
    missing = [s for s in job_skills if s not in resume_skills]
    score = 0 if not job_skills else round((len(matched) / len(job_skills)) * 100, 1)
    return matched, missing, score

def calculate_resume_quality_score(resume_skills, resume_text):
    """
    UNIQUE FEATURE: Calculate a resume quality score based on multiple factors.
    Gives student feedback on how strong their resume is.
    """
    score = 0
    feedback = []

    # Skills count (max 30 points)
    skill_points = min(len(resume_skills) * 3, 30)
    score += skill_points
    feedback.append(f"Skills found: {len(resume_skills)} ({skill_points}/30 pts)")

    # GitHub mentioned
    if "github" in resume_text.lower():
        score += 15
        feedback.append("GitHub profile present (+15 pts)")
    else:
        feedback.append("No GitHub profile mentioned (-15 pts deducted)")

    # Projects mentioned
    project_count = resume_text.lower().count("project")
    proj_points = min(project_count * 5, 20)
    score += proj_points
    feedback.append(f"Project mentions: {project_count} ({proj_points}/20 pts)")

    # Communication skill
    if "communication" in resume_text.lower():
        score += 10
        feedback.append("Communication skill listed (+10 pts)")

    # OOP or design patterns
    if "oop" in resume_text.lower() or "object oriented" in resume_text.lower():
        score += 10
        feedback.append("OOP/design knowledge mentioned (+10 pts)")

    # Certification/courses
    if "course" in resume_text.lower() or "certif" in resume_text.lower():
        score += 15
        feedback.append("Certifications/courses listed (+15 pts)")

    total = min(score, 100)
    return total, feedback

# ===================== REPORT GENERATION =====================

def generate_job_analysis(job_text, job_skills, job_files):
    """Generate a detailed job analysis report."""
    report = "JOB ANALYSIS REPORT\n"
    report += "=" * 40 + "\n"
    report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
    report += f"Job files analyzed: {', '.join(job_files)}\n\n"
    report += "Skills and Keywords Found in Job Postings:\n"
    report += "-" * 40 + "\n"
    for i, skill in enumerate(job_skills, 1):
        report += f"  {i:2}. {skill}\n"
    report += f"\nTotal skills identified: {len(job_skills)}\n"
    return report

def generate_skill_gap_report(job_skills, resume_skills, matched, missing, score):
    """Generate skill gap analysis report."""
    report = "SKILL GAP REPORT\n"
    report += "=" * 40 + "\n"
    report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
    report += f"Match Score: {score}%\n\n"

    if score >= 80:
        report += "Status: EXCELLENT - You are a strong candidate!\n\n"
    elif score >= 60:
        report += "Status: GOOD - You qualify with some gaps to fill.\n\n"
    elif score >= 40:
        report += "Status: MODERATE - Improve key skills before applying.\n\n"
    else:
        report += "Status: NEEDS WORK - Build more skills first.\n\n"

    report += "Matched Skills:\n"
    report += "-" * 25 + "\n"
    for skill in matched:
        report += f"  [YES] {skill}\n"

    report += "\nMissing Skills:\n"
    report += "-" * 25 + "\n"
    for skill in missing:
        report += f"  [NO]  {skill}\n"

    report += f"\nSummary: {len(matched)}/{len(job_skills)} skills matched.\n"
    return report

def generate_resume_suggestions(job_skills, resume_skills, missing, resume_quality, quality_feedback):
    """Generate tailored resume improvement suggestions."""
    output = "TAILORED RESUME SUGGESTIONS\n"
    output += "=" * 40 + "\n"
    output += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"

    # Resume quality score section (unique feature)
    output += f"Resume Quality Score: {resume_quality}/100\n"
    output += "-" * 30 + "\n"
    for fb in quality_feedback:
        output += f"  - {fb}\n"

    output += "\n\nImmediate Improvements (Based on Job Requirements):\n"
    output += "-" * 40 + "\n"
    for skill in job_skills:
        if skill in missing:
            output += f"  [ADD]    {skill} - not found in your resume, add it!\n"
        else:
            output += f"  [KEEP]   {skill} - already present, highlight it more.\n"

    output += "\n\nSuggested Resume Bullet Points to Add:\n"
    output += "-" * 40 + "\n"
    for skill in job_skills[:6]:
        output += f"  - Developed {skill}-based projects with proper documentation and GitHub commits.\n"

    output += "\n\nGeneral Resume Tips for Students:\n"
    output += "-" * 40 + "\n"
    tips = [
        "Keep resume to 1 page for fresher/intern applications.",
        "Add your GitHub profile link at the top.",
        "Use action verbs: Built, Developed, Implemented, Designed.",
        "Include a 2-3 line summary at the top of the resume.",
        "List projects with tools used and what problem was solved.",
        "Quantify results: 'Improved accuracy by 15%' is better than 'Improved accuracy'.",
        "Customize resume keywords to match each job description.",
        "Remove unrelated hobbies unless they show teamwork or leadership.",
    ]
    for i, tip in enumerate(tips, 1):
        output += f"  {i}. {tip}\n"

    if missing:
        output += "\n\nTop Priority Skills to Learn Before Applying:\n"
        output += "-" * 40 + "\n"
        for skill in missing[:5]:
            output += f"  >> {skill} (add to resume after learning)\n"

    return output

def generate_interview_questions(job_skills, kb_text, job_title="Software Intern"):
    """Generate comprehensive interview questions from KB and job skills."""
    questions = "INTERVIEW QUESTIONS\n"
    questions += "=" * 40 + "\n"
    questions += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
    questions += f"Target Role: {job_title}\n\n"

    questions += "TECHNICAL QUESTIONS (Based on Job Requirements):\n"
    questions += "-" * 40 + "\n"
    for i, skill in enumerate(job_skills, 1):
        questions += f"  Q{i}a. Explain your understanding of {skill}.\n"
        questions += f"  Q{i}b. How have you used {skill} in a project or course?\n\n"

    questions += "HR AND BEHAVIORAL QUESTIONS:\n"
    questions += "-" * 40 + "\n"
    hr_questions = [
        "Tell me about yourself. (Keep it to 2 minutes)",
        "Why are you interested in this role?",
        "Where do you see yourself in 3-5 years?",
        "Describe your best academic or project work.",
        "What are your top 3 strengths?",
        "What is one weakness you are working to improve?",
        "Why should we hire you over other candidates?",
        "Tell me about a challenge you faced and how you solved it.",
        "How do you manage your time when working on multiple tasks?",
        "Are you comfortable working in a team? Give an example.",
    ]
    for i, q in enumerate(hr_questions, 1):
        questions += f"  {i}. {q}\n"

    questions += "\n\nQUESTIONS FROM YOUR KNOWLEDGE BASE:\n"
    questions += "-" * 40 + "\n"
    kb_lines = [line.strip() for line in kb_text.splitlines()
                if line.strip() and len(line.strip()) > 20
                and not line.strip().startswith("---")
                and not line.strip().startswith("===")]
    for i, line in enumerate(kb_lines[:12], 1):
        questions += f"  {i}. How would you explain this in an interview: \"{line[:80]}\"?\n"

    questions += "\n\nQUICK PREPARATION TIPS:\n"
    questions += "-" * 40 + "\n"
    questions += "  1. Use the STAR method: Situation, Task, Action, Result.\n"
    questions += "  2. Prepare 2-3 project explanations in full detail.\n"
    questions += "  3. Have your GitHub portfolio ready to show.\n"
    questions += "  4. Research the company before the interview.\n"
    questions += "  5. Arrive 10 minutes early or log in 5 minutes before online interviews.\n"

    return questions

def generate_preparation_plan(matched, missing, score, company="Target Company"):
    """
    UNIQUE FEATURE: Generate a personalized week-by-week preparation plan.
    """
    plan = "PERSONALIZED PREPARATION PLAN\n"
    plan += "=" * 40 + "\n"
    plan += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
    plan += f"Company: {company}\n"
    plan += f"Current Match Score: {score}%\n\n"

    plan += "WEEK 1 - IMMEDIATE ACTIONS:\n"
    plan += "-" * 30 + "\n"
    plan += "  Day 1-2: Update resume with matched skills highlighted.\n"
    plan += "  Day 3-4: Clean up GitHub profile and pin top 3 projects.\n"
    plan += "  Day 5-7: Practice answers to HR questions out loud.\n\n"

    plan += "WEEK 2 - SKILL BUILDING:\n"
    plan += "-" * 30 + "\n"
    if missing:
        for i, skill in enumerate(missing[:3], 1):
            plan += f"  Day {i*2-1}-{i*2}: Study and practice {skill}.\n"
    else:
        plan += "  All required skills present! Focus on deepening knowledge.\n"
    plan += "\n"

    plan += "WEEK 3 - INTERVIEW PREPARATION:\n"
    plan += "-" * 30 + "\n"
    plan += "  Day 1-3: Practice technical questions from the question bank.\n"
    plan += "  Day 4-5: Do a mock interview with a friend or record yourself.\n"
    plan += "  Day 6-7: Review company background and prepare smart questions to ask.\n\n"

    plan += "WEEK 4 - FINAL POLISH:\n"
    plan += "-" * 30 + "\n"
    plan += "  Final resume review and proofread.\n"
    plan += "  Prepare outfit and logistics for interview day.\n"
    plan += "  Get a good sleep the night before!\n\n"

    plan += "CONFIDENCE TIPS:\n"
    plan += "-" * 30 + "\n"
    plan += "  - You have matched skills - mention ALL of them.\n"
    plan += "  - Be honest about gaps but show willingness to learn.\n"
    plan += "  - Employers love enthusiasm and a good attitude.\n"
    plan += "  - Practice makes perfect - prepare daily!\n"

    return plan

# ===================== APPLICATION TRACKER =====================

def create_or_update_tracker():
    """Create applications tracker CSV if it doesn't exist."""
    path = os.path.join(TRACKER_DIR, "applications.csv")
    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "application_id", "company", "role", "source", "status",
                "applied_date", "interview_date", "follow_up_date", "next_action", "notes"
            ])
            # Sample data
            writer.writerow([
                "APP-001", "ABC Tech Solutions", "Junior AI Engineer Intern", "LinkedIn",
                "Interview Scheduled", "2026-04-28", "2026-05-05", "2026-05-08",
                "Revise Python, ML, explain GitHub projects", "Resume tailored and submitted"
            ])
            writer.writerow([
                "APP-002", "DataMinds Pakistan", "Python Developer Intern", "Rozee.pk",
                "Applied", "2026-04-27", "", "2026-05-04",
                "Wait for response, follow up if no reply", "Applied via email"
            ])
            writer.writerow([
                "APP-003", "TechVenture Labs", "AI Research Intern", "WhatsApp Poster",
                "Not Applied", "", "", "",
                "Tailor resume for research role and apply ASAP", "Deadline: May 10"
            ])
        print(f"  [TRACKER] New tracker created at {path}")
    else:
        print(f"  [TRACKER] Existing tracker found at {path}")
    return path

def add_application_interactively():
    """
    UNIQUE FEATURE: Allow student to add a new application entry interactively.
    """
    path = os.path.join(TRACKER_DIR, "applications.csv")
    print("\n--- Add New Job Application ---")

    # Generate next APP-ID
    existing_ids = []
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                existing_ids.append(row.get("application_id", "APP-000"))
    next_num = len(existing_ids) + 1
    app_id = f"APP-{next_num:03}"

    print(f"  Application ID will be: {app_id}")
    company = input("  Company name: ").strip() or "Unknown Company"
    role = input("  Role/Position: ").strip() or "Intern"
    source = input("  Where did you find it? (LinkedIn/Rozee/WhatsApp): ").strip() or "Other"
    status_options = ["Not Applied", "Applied", "Shortlisted", "Interview Scheduled", "Rejected", "Offered"]
    print("  Status options: " + " | ".join(status_options))
    status = input("  Current status: ").strip() or "Not Applied"
    applied_date = input(f"  Applied date (YYYY-MM-DD) or leave blank: ").strip()
    interview_date = input("  Interview date (YYYY-MM-DD) or leave blank: ").strip()
    follow_up_date = input("  Follow-up date (YYYY-MM-DD) or leave blank: ").strip()
    next_action = input("  Next action to take: ").strip() or "Review and apply"
    notes = input("  Any notes: ").strip()

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([app_id, company, role, source, status,
                        applied_date, interview_date, follow_up_date, next_action, notes])
    print(f"\n  [SAVED] Application {app_id} added successfully!")

def show_application_dashboard():
    """
    UNIQUE FEATURE: Show an application status dashboard with counts.
    """
    path = os.path.join(TRACKER_DIR, "applications.csv")
    if not os.path.exists(path):
        print("  No tracker file found. Run the agent first.")
        return

    status_counts = {}
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
            status = row.get("status", "Unknown")
            status_counts[status] = status_counts.get(status, 0) + 1

    print("\n" + "=" * 50)
    print("   APPLICATION DASHBOARD")
    print("=" * 50)
    print(f"  Total Applications: {len(rows)}\n")
    print("  Status Breakdown:")
    print("  " + "-" * 35)

    status_icons = {
        "Not Applied": "[  ]",
        "Applied": "[->]",
        "Shortlisted": "[**]",
        "Interview Scheduled": "[!!]",
        "Rejected": "[XX]",
        "Offered": "[$$]",
    }

    for status, count in status_counts.items():
        icon = status_icons.get(status, "[ ?]")
        bar = "#" * count
        print(f"  {icon} {status:<25} {count:>2}  {bar}")

    print("\n  Recent Applications:")
    print("  " + "-" * 35)
    for row in rows[-5:]:
        print(f"  {row['application_id']} | {row['company'][:20]:<20} | {row['status']}")

    print()

# ===================== REMINDERS =====================

def generate_reminders():
    """Generate smart reminders based on application status and dates."""
    tracker_path = os.path.join(TRACKER_DIR, "applications.csv")
    reminders = "APPLICATION REMINDERS\n"
    reminders += "=" * 40 + "\n"
    reminders += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"

    if not os.path.exists(tracker_path):
        reminders += "No tracker file found. Run agent to create tracker.\n"
        return reminders

    today = date.today()
    urgent = []
    upcoming = []
    general = []

    with open(tracker_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            app_id = row.get("application_id", "")
            company = row.get("company", "")
            role = row.get("role", "")
            status = row.get("status", "")
            interview_date = row.get("interview_date", "")
            follow_up_date = row.get("follow_up_date", "")
            next_action = row.get("next_action", "")

            # Check urgency based on dates
            urgency = "GENERAL"
            if interview_date:
                try:
                    idate = datetime.strptime(interview_date, "%Y-%m-%d").date()
                    days_until = (idate - today).days
                    if days_until < 0:
                        urgency = "OVERDUE"
                    elif days_until == 0:
                        urgency = "TODAY"
                    elif days_until <= 3:
                        urgency = "URGENT"
                    elif days_until <= 7:
                        urgency = "THIS WEEK"
                except:
                    pass

            reminder = f"[{app_id}] {role} at {company}\n"
            reminder += f"   Status: {status}\n"

            if status.lower() == "interview scheduled":
                reminder += f"   Interview: {interview_date}\n"
                reminder += f"   Next Action: {next_action}\n"
                reminder += f"   TIP: Prepare Python/ML basics, practice project explanations.\n"
                if urgency in ["TODAY", "URGENT", "OVERDUE", "THIS WEEK"]:
                    urgent.append(f"[{urgency}] " + reminder)
                else:
                    upcoming.append(reminder)

            elif status.lower() == "not applied":
                reminder += f"   Next Action: Tailor resume and apply ASAP.\n"
                general.append(reminder)

            elif status.lower() == "applied":
                reminder += f"   Follow-up Date: {follow_up_date}\n"
                reminder += f"   Next Action: {next_action}\n"
                reminder += f"   TIP: Follow up politely if no response by follow-up date.\n"
                general.append(reminder)

            elif status.lower() == "shortlisted":
                reminder += f"   Next Action: {next_action}\n"
                reminder += f"   TIP: Prepare intensively for upcoming interview rounds.\n"
                upcoming.append(reminder)

    if urgent:
        reminders += "URGENT - ACTION NEEDED NOW:\n"
        reminders += "-" * 35 + "\n"
        for r in urgent:
            reminders += r + "\n"

    if upcoming:
        reminders += "UPCOMING ACTIONS:\n"
        reminders += "-" * 35 + "\n"
        for r in upcoming:
            reminders += r + "\n"

    if general:
        reminders += "GENERAL REMINDERS:\n"
        reminders += "-" * 35 + "\n"
        for r in general:
            reminders += r + "\n"

    if not urgent and not upcoming and not general:
        reminders += "No active reminders. Add applications to the tracker!\n"

    return reminders

# ===================== FILE SAVING =====================

def save_text(path, content):
    """Save text content to a file."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# ===================== MENU SYSTEM =====================

def show_menu():
    """Display the main menu."""
    print("\n" + "-" * 45)
    print("  MAIN MENU")
    print("-" * 45)
    print("  1. Run Full Agent (All Features)")
    print("  2. View Application Dashboard")
    print("  3. Add New Job Application")
    print("  4. View Reminders Only")
    print("  5. Exit")
    print("-" * 45)
    return input("  Enter your choice (1-5): ").strip()

# ===================== MAIN AGENT RUN =====================

def run_full_agent():
    """Run all agent features and save outputs."""
    print("\n[AGENT] Starting CareerPrep Job-Hunting Agent...\n")

    # Step 1: Read all input files
    print("[1/7] Reading input files...")
    job_text, job_files = read_text_files(JOB_DIR)
    resume_text, resume_files = read_text_files(RESUME_DIR)
    kb_text, kb_files = read_text_files(KB_DIR)

    if not job_files:
        print("  ERROR: No .txt files found in input_jobs/. Please add job posters.")
        return
    if not resume_files:
        print("  ERROR: No .txt files found in input_resumes/. Please add resume.")
        return
    if not kb_files:
        print("  ERROR: No .txt files found in input_kb/. Please add KB files.")
        return

    print(f"  Job files: {job_files}")
    print(f"  Resume files: {resume_files}")
    print(f"  KB files: {kb_files}")

    # Step 2: Extract skills and keywords
    print("\n[2/7] Extracting skills and keywords...")
    job_skills = extract_keywords(job_text)
    resume_skills = extract_keywords(resume_text)
    matched, missing, score = compare_skills(job_skills, resume_skills)
    job_title = extract_job_title(job_text)
    company = extract_company(job_text)
    resume_quality, quality_feedback = calculate_resume_quality_score(resume_skills, resume_text)

    print(f"  Job skills found: {len(job_skills)}")
    print(f"  Resume skills found: {len(resume_skills)}")
    print(f"  Match score: {score}%")
    print(f"  Resume quality score: {resume_quality}/100")

    # Step 3: Generate all reports
    print("\n[3/7] Generating reports...")
    job_report = generate_job_analysis(job_text, job_skills, job_files)
    gap_report = generate_skill_gap_report(job_skills, resume_skills, matched, missing, score)
    resume_suggestions = generate_resume_suggestions(job_skills, resume_skills, missing, resume_quality, quality_feedback)
    interview_questions = generate_interview_questions(job_skills, kb_text, job_title)
    preparation_plan = generate_preparation_plan(matched, missing, score, company)

    # Step 4: Create/update tracker
    print("\n[4/7] Setting up application tracker...")
    create_or_update_tracker()

    # Step 5: Generate reminders
    print("\n[5/7] Generating reminders...")
    reminders = generate_reminders()

    # Step 6: Create final summary report
    print("\n[6/7] Creating final summary report...")
    final_report = "CAREERPREP JOB-HUNTING AGENT - FINAL REPORT\n"
    final_report += "=" * 50 + "\n"
    final_report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    final_report += f"Agent Version: 1.0 | Course: Agentic AI\n\n"
    final_report += f"SUMMARY:\n"
    final_report += f"  Job files analyzed: {len(job_files)}\n"
    final_report += f"  Match score: {score}%\n"
    final_report += f"  Resume quality: {resume_quality}/100\n"
    final_report += f"  Skills matched: {len(matched)}/{len(job_skills)}\n"
    final_report += f"  Skills to improve: {len(missing)}\n\n"
    final_report += "=" * 50 + "\n\n"
    final_report += job_report + "\n" + gap_report + "\n"
    final_report += resume_suggestions + "\n" + interview_questions + "\n"
    final_report += preparation_plan + "\n" + reminders

    # Step 7: Save all outputs
    print("\n[7/7] Saving all output files...")
    save_text(os.path.join(OUTPUT_DIR, "job_analysis_report.txt"), job_report)
    save_text(os.path.join(OUTPUT_DIR, "skill_gap_report.txt"), gap_report)
    save_text(os.path.join(OUTPUT_DIR, "tailored_resume_suggestions.txt"), resume_suggestions)
    save_text(os.path.join(OUTPUT_DIR, "interview_questions.txt"), interview_questions)
    save_text(os.path.join(OUTPUT_DIR, "preparation_plan.txt"), preparation_plan)
    save_text(os.path.join(OUTPUT_DIR, "final_agent_report.txt"), final_report)
    save_text(os.path.join(TRACKER_DIR, "reminders.txt"), reminders)

    print("\n" + "=" * 50)
    print("  AGENT COMPLETED SUCCESSFULLY!")
    print("=" * 50)
    print(f"  Match Score:       {score}%")
    print(f"  Resume Quality:    {resume_quality}/100")
    print(f"  Skills Matched:    {len(matched)}/{len(job_skills)}")
    print(f"  Missing Skills:    {len(missing)}")
    print(f"  Outputs saved in:  {OUTPUT_DIR}/")
    print(f"  Tracker saved in:  {TRACKER_DIR}/")
    print("=" * 50)

# ===================== ENTRY POINT =====================

def main():
    """Main entry point with menu-based interface."""
    ensure_folders()
    print_banner()

    while True:
        choice = show_menu()

        if choice == "1":
            run_full_agent()
        elif choice == "2":
            show_application_dashboard()
        elif choice == "3":
            add_application_interactively()
        elif choice == "4":
            reminders = generate_reminders()
            print("\n" + reminders)
        elif choice == "5":
            print("\n  Goodbye! Good luck with your job search! :)\n")
            break
        else:
            print("  Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main()
