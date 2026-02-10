# CSIS V1 — Customer Signal Intelligence System

**Turn thousands of messy app reviews into clear, prioritized product fixes — automatically.**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)](https://streamlit.io/)
[![NLP & ML](https://img.shields.io/badge/NLP%20%26%20ML-spaCy%20%7C%20TF--IDF%20%7C%20K--Means-green)](https://spacy.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

<p align="center">
  <img src="./imgs/image3.png" alt="CSIS Streamlit Dashboard showing ranked issues and customer quotes" width="800"/>
  <br/><em>Executive summary(dark theme)</em>
</p>

## In One Sentence

CSIS V1 automatically reads Google Play Store reviews, groups similar complaints, ranks what to fix first, and shows real user quotes — so product teams know **exactly** what users hate and why.

No more spending hours scrolling through thousands of 1–2 star reviews.

## Why This Matters

App developers and product managers receive tons of feedback every day, but most of it is:

- Too much to read manually
- Full of typos, slang, emojis, and repetition
- Hard to identify which problems hurt the most

**CSIS solves this** by turning raw, chaotic text into clean, prioritized insights — like having a smart assistant that highlights the top 3–5 issues worth fixing right now.

## Key Features

- Automatic complaint grouping — finds patterns like “app crashes on login”, “sync never works”, “paywall too aggressive”
- Smart priority scoring — combines how common the issue is + how angry users are (thumbs-up) + whether it’s getting worse
- Real customer evidence — shows actual quotes, not just summaries
- Beautiful Streamlit dashboard — pick any app, see executive summary, ranked issues, risk levels (High/Medium/Low), and action recommendations
- Works on real data — tested on 15 popular apps (to-do, habit trackers, calendars)

## Dashboard Preview

<p align="center">
  <img src="./imgs/image.png" alt="Diagnostic card showing issue name, priority score, percentage of reviews, and example user quotes" width="780"/>
  <br/><em>Example issue card — clear metrics + real user voice</em>
</p>

<p align="center">
  <img src="./imgs/image2.png" alt="Table of ranked issues with priority score, share %, thumbs-up, trend" width="780"/>
  <br/><em>Ranked action view — what to fix first</em>
</p>

## Data Source

- **Dataset**: Google Play Store App Reviews (public Kaggle dataset)
- **Scope**: 15 apps from productivity category (task management, habit trackers, calendars)
- **Fields used**: review text, star rating, thumbs-up count, developer reply, timestamp, app version

## How It Works (Technical Overview)

1. **Clean messy reviews**
   - Remove emojis, links, weird characters
   - Standardize dates, add useful flags (e.g. “has developer reply?”)

2. **Smart text understanding with NLP**
   - Use **spaCy** to break text into words, keep meaningful ones (nouns, verbs, adjectives)
   - Preserve negations (“not working”, “never syncs”) so meaning isn’t lost

3. **Turn words into numbers**
   - **TF-IDF** vectorization (unigrams + bigrams)
   - Focus on meaningful phrases like “app crash”, “premium locked”, “widget broken”

4. **Group similar complaints**
   - **K-Means clustering** to find natural groups
   - Interpreted clusters into clear labels:
     - Crashes & performance
     - Paywall / premium complaints
     - Sync & data loss
     - Login / connectivity blocks
     - Reminder / notification bugs
     - Widget & UI issues

5. **Decide what matters most**
   - Custom **Priority Score** =  
     (how frequent) × (how upvoted) × (trend direction) × (low dev reply penalty)

6. **Show everything nicely**
   - Streamlit dashboard with:
     - App selector
     - Executive summary
     - Ranked issue cards
     - Risk tags (High / Medium / Low)
     - Real quotes + metrics

## Real Insights Discovered

Across 15 apps:

- **Crashes & bugs** were the #1 complaint almost everywhere
- **Paywall frustration** appeared in almost every freemium app
- **Sync problems** hurt habit trackers badly
- Apps with **low developer replies** had angrier, more upvoted negative reviews

## Tech Stack

- **Core Language**: Python 3.9+
- **NLP**: spaCy (lemmatization & POS filtering)
- **Vectorization**: scikit-learn TF-IDF
- **Clustering**: scikit-learn K-Means
- **Data Handling**: pandas, NumPy
- **Dashboard**: Streamlit + custom CSS (dark professional theme)

## Quick Start

1. Clone the repo
   ```bash
   git clone https://github.com/IAmHarshit0/CSIS-V1.git
   cd CSIS-V1
   ```

2. Install dependencies

   ```bash
   pip install -r requirements.txt
   ```

3. Run the dashboard
   ```bash
   streamlit run app.py
   ```

> 📌 Full step-by-step setup + sample data coming soon.

## Current Limitations

- K-Means sometimes merges similar-but-different issues
- TF-IDF misses some deep context (transformers would understand better)
- Trend detection is basic (time-based, not tied to app versions)

## Future Improvements

- Switch to **Sentence-BERT** or **BERTopic** for richer topics
- Add time-series sentiment & issue trends
- Cross-app comparison benchmarking
- Export reports (PDF / CSV)
- Live review fetching from Play Store API

## License

MIT License — feel free to use, modify, and learn from this project.

## Acknowledgments & Motivation

Built to bridge **raw customer feedback** and **actionable product decisions**.
Perfect portfolio piece for roles in:

- Data Science
- NLP Engineering
- Product Analytics
- AI-for-Business / Customer Insights

---

**CSIS V1** — because the best product decisions start with really **listening** to users.

