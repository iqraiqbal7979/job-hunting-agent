# Reflection - CareerPrep Job-Hunting Agent

## What I Built

I built a file-driven Job-Hunting Agent called CareerPrep. The agent reads job posters, resume files, and knowledge base notes from local folders. It then analyzes the content and generates multiple useful outputs to help a student manage their job search.

The agent follows the GAME framework:
- **Goal**: Help a student find, apply for, and prepare for jobs systematically
- **Actions**: Read files, extract keywords, match skills, generate reports, track applications
- **Memory**: Keeps application history in CSV and generates reminders from stored dates
- **Environment**: Local file system with organized input and output folders

## Features Implemented

### Minimum Requirements (All Completed)
- File reading from input_jobs, input_resumes, and input_kb folders
- Job analysis report with skill extraction
- Skill gap report with match score
- Resume tailoring suggestions
- Interview questions generated from KB content
- Application tracker with CSV status fields
- Reminders generated based on status and dates

### Unique Features Added (For Extra Marks)
1. **Resume Quality Score**: Gives the student a score out of 100 based on GitHub presence, project count, certifications, and skills. Provides specific feedback on what to improve.

2. **Personalized Preparation Plan**: Generates a week-by-week study plan based on the student's specific skill gaps. If the student is missing Python, the plan schedules Python practice in Week 2.

3. **Menu-Based Interface**: Instead of running everything at once, the student can choose from a menu: Full Run, Dashboard, Add Application, View Reminders, or Exit.

4. **Application Dashboard**: Shows counts per status (Not Applied, Applied, Interview Scheduled, etc.) with a simple bar chart using # symbols.

5. **Interactive Application Entry**: The student can add a new job application interactively without opening the CSV manually.

6. **Smart Reminder Urgency**: Reminders are categorized as URGENT (within 3 days), THIS WEEK, UPCOMING, or GENERAL based on today's date.

## How I Tested the Agent

1. Added two sample job posters with real skill keywords (Python, ML, GitHub, etc.)
2. Added a sample student resume with some but not all required skills
3. Added knowledge base notes from course slides and job fair materials
4. Ran the agent and verified all 7 output files were generated
5. Checked that the match score was calculated correctly
6. Verified the tracker CSV was created with sample data
7. Verified reminders were generated based on application status
8. Tested the dashboard and interactive menu

## What I Learned

- How to design a simple AI agent using the GAME framework
- How to read and process multiple text files using Python's os and csv libraries
- How to extract keywords from unstructured text using string matching
- How to generate structured reports from extracted data
- How file-driven agents work without needing an LLM API
- How to organize a project with proper folder structure and documentation
- How to use GitHub for version control of a project

## Challenges Faced

- Keyword extraction is simple string matching which can miss synonyms (e.g., "ML" vs "machine learning"). A better approach would use NLP or an LLM.
- The resume quality score is based on simple heuristics, not actual AI analysis.
- Dates are typed manually into the CSV which can cause format errors.

## What I Would Improve with More Time

- Add PDF and DOCX file reading for more flexible input
- Integrate an LLM API (like Claude or GPT) for smarter skill extraction and cover letter generation
- Build a Streamlit web interface for a better user experience
- Add automatic date format validation in the tracker
- Add a cover letter generator using the job description and resume

## Declaration

I built and tested this agent myself. I understand the code and can explain every function and its purpose.

Student Name: iqra iqbal  
Roll Number: 22f-3087 
Date: 4/28/2026
