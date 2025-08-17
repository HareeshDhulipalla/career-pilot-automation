from resume_parser import parse_resume
from job_scraper import scrape_indeed_jobs
from job_matcher import get_match_score
from auto_apply import apply_to_job
from email_notifier import send_email
import csv
import os

print("📝 Parsing resume...")
resume_data = parse_resume("resume.pdf")
keywords = resume_data['skills']
print("✅ Extracted skills:", keywords)

applied_links = set()
if os.path.exists("applied_jobs.csv"):
    with open("applied_jobs.csv", "r") as f:
        reader = csv.reader(f)
        applied_links = set(row[1] for row in reader)

print("🔍 Scraping jobs...")
all_jobs = []
for skill in keywords:
    jobs = scrape_indeed_jobs(skill)
    print(f"🔎 Found {len(jobs)} jobs for skill: {skill}")
    all_jobs += jobs

print(f"🧠 Matching from total {len(all_jobs)} jobs...")
for job in all_jobs:
    job_text = job['title']
    score = get_match_score(" ".join(keywords), job_text)
    print(f"📊 Score for {job['title']}: {score:.2f}")

    if score > 0.3 and job['link'] not in applied_links:
        print(f"✅ Applying to {job['title']} ({job['link']})")
        apply_to_job(job['link'])
        send_email(job['title'], job['link'], "haridhulipalla2002@gmail.com")

        with open("applied_jobs.csv", "a", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([job['title'], job['link']])

    else:
        print("⏭ Skipped")
