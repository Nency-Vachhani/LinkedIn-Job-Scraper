import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("jobs.csv")

company_counts = df["Company"].value_counts()

company_counts.plot(kind="bar")

plt.title("Job Frequency by Company")
plt.xlabel("Company")
plt.ylabel("Number of Jobs")

plt.show()