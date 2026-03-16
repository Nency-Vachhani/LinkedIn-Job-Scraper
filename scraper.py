from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# Start Chrome
driver = webdriver.Chrome()

# Open LinkedIn job search page
driver.get("https://www.linkedin.com/jobs/search/?keywords=python%20developer&location=India")

# Wait for page to load
time.sleep(5)

# Scroll page to load more jobs
for i in range(5):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

# Find elements
titles = driver.find_elements(By.CLASS_NAME, "base-search-card__title")
companies = driver.find_elements(By.CLASS_NAME, "base-search-card__subtitle")
dates = driver.find_elements(By.TAG_NAME, "time")

jobs = []

# Collect data safely
for i in range(len(titles)):
    
    title = titles[i].text.strip()
    company = companies[i].text.strip()
    
    if i < len(dates):
        date = dates[i].text.strip()
    else:
        date = "N/A"

    # Save only valid rows
    if title != "" and company != "":
        jobs.append({
            "Job Title": title,
            "Company": company,
            "Posted": date
        })

# Create DataFrame
df = pd.DataFrame(jobs)

# Print data in terminal
print(df)

# Save CSV
df.to_csv("jobs.csv", index=False)

print("Jobs saved successfully!")

# Close browser
driver.quit()