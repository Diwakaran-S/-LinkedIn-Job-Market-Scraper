import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

url = "https://www.linkedin.com/jobs/search/?keywords=data%20scientist"

headers = {
"User-Agent":"Mozilla/5.0"
}

response = requests.get(url,headers=headers)

soup = BeautifulSoup(response.text,"html.parser")

jobs = soup.find_all("div",class_="base-card")

job_data = []

for job in jobs:

    title = job.find("h3")
    company = job.find("h4")
    link = job.find("a")

    if title and company and link:

        job_url = link["href"]

        job_page = requests.get(job_url,headers=headers)

        job_soup = BeautifulSoup(job_page.text,"html.parser")

        desc = job_soup.find("div",class_="show-more-less-html__markup")

        description = desc.text.strip() if desc else ""

        job_data.append({
            "title": title.text.strip(),
            "company": company.text.strip(),
            "description": description
        })

        time.sleep(1)

df = pd.DataFrame(job_data)

df.to_csv("data/jobs.csv",index=False)

print("Jobs scraped successfully!")