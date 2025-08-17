from ddgs import DDGS  # ✅ NEW package

def scrape_indeed_jobs(keyword, location="India"):
    jobs = []
    with DDGS() as ddgs:
        results = ddgs.text(f"{keyword} site:indeed.com jobs {location}", max_results=10)
        for result in results:
            if 'indeed.com' in result['href']:
                jobs.append({'title': result['title'], 'link': result['href']})
    return jobs
