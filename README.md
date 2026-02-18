# AI Based Government Scheme Advisor

This project is a Machine Learning based web application that helps users find suitable government schemes based on their needs and eligibility.

The system takes user details like name, age, gender, state, category, occupation, and income range. It also takes a query written by the user (for example: "mujhe free ilaj chahiye"). Based on this input, the model predicts the most relevant scheme category and then filters schemes according to eligibility conditions like income, state, and category.

---

## 🎯 Objective

The main goal of this project is to simplify the process of finding government schemes. Many people are not aware of schemes they are eligible for. This AI-based system helps recommend schemes in a simple and user-friendly way.

---

## ⚙️ How It Works

1. User enters personal details.
2. User selects income range.
3. User writes a query describing their need.
4. The Machine Learning model classifies the query.
5. The system checks eligibility conditions.
6. Eligible and non-eligible schemes are displayed separately.

---

## 🧠 Machine Learning Used

- Text classification using **Scikit-learn**
- TF-IDF Vectorizer for text processing
- Trained model saved using Pickle

---

## 🛠️ Technologies Used

- Python
- Flask (Backend)
- Scikit-learn (ML Model)
- Pandas & NumPy
- Bootstrap (Frontend UI)
- JSON for scheme data storage
- SQLite (optional database support)

---

## 📂 Project Structure

