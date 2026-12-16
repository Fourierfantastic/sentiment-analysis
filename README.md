# 📊 Sentiment Analysis Dashboard

An interactive web dashboard built with Streamlit that analyzes the sentiment (Positive / Neutral / Negative) of single texts or whole CSV files and shows the results as charts.

---

## 1. Problem

Businesses, students and researchers receive huge amounts of text: product reviews, survey answers, social media comments and feedback forms. Reading them one by one is slow, tiring and inconsistent, because different people judge the same sentence differently. As a result, important complaints are missed and overall public opinion is hard to see.

## 2. Goal

- Automatically detect the sentiment of any text in seconds.
- Process many texts at once by uploading a CSV file.
- Present the results visually (charts, word clouds, trends) so a non-technical person can understand them.
- Let the user download the analyzed results.

## 3. Importance

- **Saves time:** thousands of comments are analyzed in seconds instead of hours.
- **Better decisions:** shows what customers or users like and dislike.
- **Early warning:** a sudden rise in negative sentiment over time can reveal a problem early.
- **Consistent results:** the same text always gets the same score, with no human bias or fatigue.
- **Learning value:** a practical example of NLP, data analysis and dashboard building.

## 4. Technology Used

| Technology | Purpose |
|---|---|
| Python 3.9+ | Main programming language |
| Streamlit | Web interface and dashboard layout |
| VADER (vaderSentiment) | Rule-based sentiment scoring model |
| Pandas | Reading CSV files and handling data |
| Plotly | Interactive charts (pie, histogram, bar, line) |
| WordCloud + Matplotlib | Word cloud visualization |
| VS Code | Development environment |

## 5. Architecture

```
┌────────────────────────────────────────────────┐
│                  User (Browser)                │
│   Type text / Upload CSV / Use sample data     │
└───────────────────────┬────────────────────────┘
                        │
                        ▼
┌────────────────────────────────────────────────┐
│          Presentation layer  (app.py)          │
│  Streamlit UI: sidebar settings, tabs, metrics │
└───────────┬───────────────────────┬────────────┘
            │                       │
            ▼                       ▼
┌──────────────────────┐  ┌─────────────────────────┐
│  Processing layer    │  │  Visualization layer    │
│  utils/sentiment.py  │  │  utils/charts.py        │
│  - clean text        │  │  - pie / histogram      │
│  - VADER scoring     │  │  - top-word bar charts  │
│  - label assignment  │  │  - trend line           │
│  - word frequency    │  │  - word cloud           │
└──────────┬───────────┘  └────────────┬────────────┘
           │                           │
           ▼                           ▼
┌────────────────────────────────────────────────┐
│     Data layer: CSV upload / data/sample_      │
│     reviews.csv  →  results table + download   │
└────────────────────────────────────────────────┘
```

**Flow:** input → text cleaning → VADER gives a compound score from -1 to +1 → score is converted to a label using thresholds (default: ≥ 0.05 Positive, ≤ -0.05 Negative, otherwise Neutral) → charts and tables are generated → results can be downloaded as CSV.

## 6. What Problem It Solves

- Replaces slow manual reading of feedback with instant automatic analysis.
- Turns raw text into numbers and charts that anyone can understand.
- Shows which words appear most in positive and negative comments.
- Tracks how sentiment changes over time when a date column is present.
- Needs no machine learning knowledge, training data or GPU to use.

## 7. Disadvantages / Limitations

- **English only:** VADER is built for English, so Hindi or other languages give poor results.
- **Sarcasm is missed:** a sentence like "Oh great, another delay" may be scored as positive.
- **Limited context:** it is rule and dictionary based, not a deep learning model, so complex or long text can be misjudged.
- **Mixed opinions:** a sentence with both praise and complaint gets one overall score only.
- **Domain words:** slang, new words and industry terms may not be in the VADER dictionary.
- **No aspect analysis:** it cannot tell which feature (battery, price, delivery) a sentiment refers to.
- **Large files:** very big CSV files (hundreds of thousands of rows) can make the app slow because it runs locally in memory.

## 8. Future Improvements

- Use a transformer model (for example BERT or RoBERTa) for higher accuracy.
- Add Hindi and multilingual support.
- Add emotion detection (joy, anger, sadness) and aspect-based sentiment.
- Fetch live data from Twitter/X, Reddit or YouTube comments.
- Add user login and a database to save analysis history.

---

## Folder Structure

```
sentiment-dashboard/
├── app.py                   # main Streamlit app
├── requirements.txt         # dependencies
├── README.md                # project documentation
├── .streamlit/config.toml   # theme settings
├── data/sample_reviews.csv  # demo data
└── utils/
    ├── __init__.py
    ├── sentiment.py         # VADER scoring + word counts
    └── charts.py            # Plotly / word cloud charts
```

## How to Run (VS Code)

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## CSV Format

| date | review |
|---|---|
| 2026-11-01 | I love this product! |
| 2026-11-02 | Terrible quality. |

The `date` column is optional. You can choose any text column from the sidebar.