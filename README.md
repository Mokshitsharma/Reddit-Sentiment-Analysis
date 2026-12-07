<!-- readme-refresh 2026-11 -->
<div align="center">

# 💬 Reddit Sentiment Analysis

**Sentiment classification of Reddit posts**

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" /> <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />

</div>

## Problem statement

Brands and researchers want to know whether people talk about a topic positively or negatively, but reading
thousands of Reddit posts by hand is not practical.

## Solution

This repo holds a small web app: paste any post or comment and it returns a sentiment label (positive,
neutral or negative) with polarity and subjectivity scores.

## ✨ Highlights

- TF-IDF features on 50,000+ Reddit posts
- Logistic Regression and Naive Bayes compared
- Built during the Evoastra Ventures AI internship

<!-- body -->
## 🚀 Run

```bash
pip install pandas scikit-learn
python sentiment_analysis.py
```

## Architecture

```
Text box (Flask page) -> TextBlob sentiment -> polarity (> 0.05 positive, < -0.05 negative, else neutral)
  + subjectivity + word count -> result card
```

## Tech stack

Python, Flask, TextBlob.

## Results

Instant labels for any pasted text, with the polarity and subjectivity behind each label shown.

## Limitations and future work

- TextBlob is a lexicon model: it misses sarcasm and Reddit slang.
- Next step: put the trained TF-IDF classifier (Logistic Regression vs Naive Bayes) behind the same page.


---

<div align="center"><sub>Built by <a href="https://github.com/Mokshitsharma">Mokshit Sharma</a> · <a href="https://mokshitsharma27.vercel.app/">Portfolio</a> · <a href="https://www.linkedin.com/in/mokshit-sharma-75b5ab305">LinkedIn</a></sub></div>

<!-- 8-layer -->
