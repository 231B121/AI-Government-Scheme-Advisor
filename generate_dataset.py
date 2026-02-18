import random
import pandas as pd

categories = {
    "health": [
        "free ilaj", "hospital treatment", "medical help", "ayushman card",
        "bimari ka ilaj", "health insurance", "pregnancy support",
        "delivery scheme", "surgery scheme", "bpl health scheme"
    ],
    "farmer": [
        "kisan paisa", "crop insurance", "pm kisan", "tractor loan",
        "agriculture subsidy", "fasal bima", "kisan credit card",
        "beej khad subsidy", "land record scheme", "soil health card"
    ],
    "education": [
        "student scholarship", "college fees help", "school scholarship",
        "post matric scholarship", "minority scholarship",
        "education loan", "engineering scholarship",
        "iti scholarship", "nsp portal", "govt scholarship"
    ],
    "housing": [
        "ghar banane ke liye paisa", "awas yojana", "home subsidy",
        "pm awas", "rural housing", "urban housing scheme",
        "house construction help", "ghar repair scheme",
        "low income housing", "housing loan subsidy"
    ],
    "women": [
        "mahila yojana", "beti bachao", "sukanya samriddhi",
        "ujjwala yojana", "ladkiyon ki scheme",
        "women empowerment", "mahila loan",
        "pregnant women benefit", "girl child saving",
        "self help group scheme"
    ],
    "employment": [
        "job chahiye", "rozgar yojana", "mgnrega job card",
        "startup support", "business loan",
        "skill development", "self employment",
        "stand up india", "small business scheme",
        "government job help"
    ]
}

patterns = [
    "mujhe {} chahiye",
    "{} kaise milega",
    "{} ke liye apply kaise kare",
    "government {} scheme",
    "{} registration process",
    "meri family ke liye {}",
    "{} ka benefit kya hai",
    "how to apply for {}",
    "is there any {} scheme",
    "{} eligibility kya hai",
    "please tell about {}",
    "need help for {}",
    "{} ke liye paisa",
    "{} ka form kaise bhare"
]

rows = []

for category, keywords in categories.items():
    for _ in range(200):  # 200 examples per category
        keyword = random.choice(keywords)
        pattern = random.choice(patterns)
        sentence = pattern.format(keyword)
        rows.append([sentence, category])

df = pd.DataFrame(rows, columns=["text", "intent"])
df.to_csv("dataset.csv", index=False)

print("Large dataset generated successfully!")
print("Total rows:", len(df))
