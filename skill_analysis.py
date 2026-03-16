import pandas as pd
import matplotlib.pyplot as plt

skills = [
"python","sql","machine learning","deep learning",
"tensorflow","pytorch","aws","azure","gcp",
"power bi","tableau","excel","pandas","numpy",
"scikit-learn","nlp","computer vision","data analysis"
]

df = pd.read_csv("data/jobs.csv")

skill_count = {skill:0 for skill in skills}

for text in df["description"]:

    text = str(text).lower()

    for skill in skills:
        if skill in text:
            skill_count[skill] += 1

skill_df = pd.DataFrame(skill_count.items(),columns=["Skill","Count"])

skill_df = skill_df.sort_values(by="Count",ascending=False)

print("\nTop Skills in Job Market:\n")
print(skill_df)

plt.figure(figsize=(10,5))

plt.bar(skill_df["Skill"],skill_df["Count"])

plt.xticks(rotation=45)

plt.title("Most Demanded Skills (Real Job Market Data)")

plt.tight_layout()

plt.savefig("output/skill_chart.png")

plt.show()