"""Sentiment Analysis Dashboard — run with:  streamlit run app.py"""
import pandas as pd
import streamlit as st

from utils.charts import (bar_words, histogram, pie_chart, trend_chart,
                          wordcloud_fig)
from utils.sentiment import analyze_dataframe, analyze_text, top_words

st.set_page_config(page_title="Sentiment Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sentiment Analysis Dashboard")
st.caption("Analyze single texts or whole CSV files using VADER sentiment analysis.")

# ---------------- Sidebar ----------------
st.sidebar.header("Settings")
mode = st.sidebar.radio("Input mode", ["Single text", "Upload CSV", "Sample data"])
pos_th = st.sidebar.slider("Positive threshold", 0.0, 0.5, 0.05, 0.01)
neg_th = -st.sidebar.slider("Negative threshold (abs)", 0.0, 0.5, 0.05, 0.01)

# ---------------- Single text ----------------
if mode == "Single text":
    text = st.text_area("Enter text to analyze", height=150,
                        placeholder="Type or paste a review, tweet, comment...")
    if st.button("Analyze", type="primary") and text.strip():
        res = analyze_text(text, pos_th, neg_th)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Sentiment", res["sentiment"])
        c2.metric("Compound", f'{res["compound"]:.3f}')
        c3.metric("Positive", f'{res["pos"]:.2%}')
        c4.metric("Negative", f'{res["neg"]:.2%}')
        st.progress((res["compound"] + 1) / 2, text="Negative  ←→  Positive")
    elif not text.strip():
        st.info("Enter some text and click **Analyze**.")
    st.stop()

# ---------------- Load data ----------------
if mode == "Upload CSV":
    file = st.file_uploader("Upload a CSV file", type=["csv"])
    if file is None:
        st.info("Upload a CSV with a text column (and optionally a date column).")
        st.stop()
    df = pd.read_csv(file)
else:
    df = pd.read_csv("data/sample_reviews.csv")

text_col = st.sidebar.selectbox("Text column", df.columns,
                                index=list(df.columns).index("review")
                                if "review" in df.columns else 0)
date_options = ["(none)"] + list(df.columns)
date_col = st.sidebar.selectbox("Date column (optional)", date_options,
                                index=date_options.index("date")
                                if "date" in df.columns else 0)

# ---------------- Analyze ----------------
@st.cache_data(show_spinner="Analyzing...")
def run(df_, col, p, n):
    return analyze_dataframe(df_, col, p, n)

result = run(df, text_col, pos_th, neg_th)

# Filter
chosen = st.sidebar.multiselect("Filter sentiment",
                                ["Positive", "Neutral", "Negative"],
                                default=["Positive", "Neutral", "Negative"])
view = result[result["sentiment"].isin(chosen)]

# ---------------- KPIs ----------------
total = len(view)
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total texts", total)
k2.metric("Avg compound", f'{view["compound"].mean():.3f}' if total else "–")
k3.metric("% Positive", f'{(view["sentiment"] == "Positive").mean():.0%}' if total else "–")
k4.metric("% Negative", f'{(view["sentiment"] == "Negative").mean():.0%}' if total else "–")

if total == 0:
    st.warning("No rows match the current filter.")
    st.stop()

# ---------------- Charts ----------------
tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Words", "Trend", "Data"])

with tab1:
    a, b = st.columns(2)
    a.plotly_chart(pie_chart(view), use_container_width=True)
    b.plotly_chart(histogram(view), use_container_width=True)

with tab2:
    pos_texts = view.loc[view["sentiment"] == "Positive", text_col]
    neg_texts = view.loc[view["sentiment"] == "Negative", text_col]
    a, b = st.columns(2)
    a.plotly_chart(bar_words(top_words(pos_texts), "Top positive words", "#16A34A"),
                   use_container_width=True)
    b.plotly_chart(bar_words(top_words(neg_texts), "Top negative words", "#DC2626"),
                   use_container_width=True)
    st.subheader("Word cloud")
    fig = wordcloud_fig(" ".join(view[text_col].astype(str)))
    if fig:
        st.pyplot(fig)

with tab3:
    if date_col == "(none)":
        st.info("Select a date column in the sidebar to see the trend.")
    else:
        fig = trend_chart(view, date_col)
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Could not parse the date column.")

with tab4:
    st.dataframe(view, use_container_width=True)
    st.download_button("⬇️ Download results (CSV)",
                       view.to_csv(index=False).encode("utf-8"),
                       "sentiment_results.csv", "text/csv")
