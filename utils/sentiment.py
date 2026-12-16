"""Sentiment scoring helpers built on VADER (no model download needed)."""
import re
from collections import Counter

import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

_analyzer = SentimentIntensityAnalyzer()

STOPWORDS = set("""
a an the and or but if in on at to of for with is are was were be been it its this that
these those i you he she we they them my your our their me him her us not no so very just
as by from up out about into than then too can will would should could have has had do does
did am s t don didn isn wasn
""".split())


def label_from_score(compound: float, pos_th: float = 0.05, neg_th: float = -0.05) -> str:
    if compound >= pos_th:
        return "Positive"
    if compound <= neg_th:
        return "Negative"
    return "Neutral"


def analyze_text(text: str, pos_th: float = 0.05, neg_th: float = -0.05) -> dict:
    scores = _analyzer.polarity_scores(str(text))
    return {
        "compound": scores["compound"],
        "pos": scores["pos"],
        "neu": scores["neu"],
        "neg": scores["neg"],
        "sentiment": label_from_score(scores["compound"], pos_th, neg_th),
    }


def analyze_dataframe(df: pd.DataFrame, text_col: str, pos_th: float = 0.05,
                      neg_th: float = -0.05) -> pd.DataFrame:
    df = df.copy()
    df[text_col] = df[text_col].fillna("").astype(str)
    results = df[text_col].apply(lambda t: analyze_text(t, pos_th, neg_th))
    return pd.concat([df, pd.DataFrame(list(results), index=df.index)], axis=1)


def tokenize(text: str):
    words = re.findall(r"[a-zA-Z']+", str(text).lower())
    return [w for w in words if w not in STOPWORDS and len(w) > 2]


def top_words(texts, n: int = 15) -> pd.DataFrame:
    counter = Counter()
    for t in texts:
        counter.update(tokenize(t))
    return pd.DataFrame(counter.most_common(n), columns=["word", "count"])
