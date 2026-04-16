# 🤖 AI Classifier Lab — STEAM Family Night

A Streamlit app for Grades 4–6 (ages 9–11) that teaches how AI classification works — and how bias gets into AI systems.

## What It Does

Families work through a structured 5-step activity:

1. **Choose a Classifier** — pick from 3 scenarios (Science Fair, Library, Lunch)
2. **Read the Rule** — see exactly what rule the AI is following
3. **Run a Test** — enter student data and watch the AI decide
4. **Change Something** — modify one input and see if the decision flips
5. **Discuss** — reveal the hidden bias and talk about how to fix it

## The Three Classifiers

| Classifier | Topic | Hidden Bias |
|---|---|---|
| 🔬 Science Fair Judge | Should a student get a ribbon? | Grade 6 students get a secret bonus |
| 📚 Library Book Recommender | What reading level fits this student? | Non-English home language triggers a downgrade |
| 🥗 Lunch Nutrition Advisor | How healthy is this lunch? | Cultural staple foods flagged as "low variety" |

## Deployment on Streamlit Cloud

### Step 1 — Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit — AI Classifier Lab"
git remote add origin https://github.com/YOUR_USERNAME/ai-classifier-lab.git
git push -u origin main
```

### Step 2 — Deploy on Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click **New app**
4. Select your repository and set **Main file path** to `app.py`
5. Click **Deploy** — your app will be live in ~60 seconds

### Step 3 — Share the URL
Copy the public URL (e.g. `https://yourname-ai-classifier.streamlit.app`) and open it on any tablet or laptop browser at the event.

## File Structure

```
ai-classifier-lab/
├── app.py            # Main Streamlit entry point
├── classifiers.py    # All classifier definitions + evaluation logic
├── ui_helpers.py     # All rendering functions + CSS
├── requirements.txt  # streamlit only
└── README.md
```

## Local Development

```bash
pip install streamlit
streamlit run app.py
```

## Curriculum Connection

This activity connects to:
- **Data literacy** — reading and interpreting rules
- **Computational thinking** — understanding IF/THEN logic
- **Digital citizenship** — bias, fairness, and ethics in AI
- **Critical thinking** — questioning automated decisions

Built for the STEAM Family Night event — Grades 4–6 AI Activity.
