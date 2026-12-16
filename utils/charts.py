"""Plotly / matplotlib chart builders."""
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud

COLORS = {"Positive": "#16A34A", "Neutral": "#9CA3AF", "Negative": "#DC2626"}


def pie_chart(df: pd.DataFrame):
    counts = df["sentiment"].value_counts().reset_index()
    counts.columns = ["sentiment", "count"]
    return px.pie(counts, names="sentiment", values="count", hole=0.45,
                  color="sentiment", color_discrete_map=COLORS,
                  title="Sentiment distribution")


def histogram(df: pd.DataFrame):
    return px.histogram(df, x="compound", nbins=30, color="sentiment",
                        color_discrete_map=COLORS,
                        title="Compound score distribution")


def trend_chart(df: pd.DataFrame, date_col: str):
    d = df.copy()
    d[date_col] = pd.to_datetime(d[date_col], errors="coerce")
    d = d.dropna(subset=[date_col])
    if d.empty:
        return None
    daily = d.set_index(date_col).resample("D")["compound"].mean().reset_index()
    return px.line(daily, x=date_col, y="compound", markers=True,
                   title="Average sentiment over time")


def bar_words(words_df: pd.DataFrame, title: str, color: str):
    fig = px.bar(words_df.sort_values("count"), x="count", y="word",
                 orientation="h", title=title)
    fig.update_traces(marker_color=color)
    return fig


def wordcloud_fig(text: str, colormap: str = "viridis"):
    if not text.strip():
        return None
    wc = WordCloud(width=800, height=400, background_color="white",
                   colormap=colormap).generate(text)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    return fig
