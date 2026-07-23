
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="GCC India AI Hiring - Sentiment Monitor", layout="wide")
st.title("⚡ REAL-TIME SENTIMENT DASHBOARD: GCC INDIA & AI HIRING")

df = pd.read_csv("GCC_India_Sentiment_Analysis_Jupyter.csv")

if not df.empty:
    m1, m2, m3, m4 = st.columns(4)
    total = len(df)
    m1.metric("TOTAL STREAMED", f"{total}")
    m2.metric("POSITIVE", f"{round((df['Sentiment']=='Positive').mean()*100, 1)}%")
    m3.metric("NEUTRAL", f"{round((df['Sentiment']=='Neutral').mean()*100, 1)}%")
    m4.metric("NEGATIVE", f"{round((df['Sentiment']=='Negative').mean()*100, 1)}%")
    
    col1, col2 = st.columns([1.6, 1])
    with col1:
        ct = pd.crosstab(df['Source_Category'], df['Sentiment']).reset_index()
        fig_bar = px.bar(ct, x='Source_Category', y=['Positive', 'Neutral', 'Negative'],
                         barmode='group', color_discrete_map={'Positive': '#10b981', 'Neutral': '#3b82f6', 'Negative': '#ef4444'},
                         template="plotly_dark", title="Sentiment by Source Category")
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with col2:
        fig_pie = px.pie(df, names='Sentiment', hole=0.55, color='Sentiment',
                         color_discrete_map={'Positive': '#10b981', 'Neutral': '#3b82f6', 'Negative': '#ef4444'},
                         template="plotly_dark", title="Overall Sentiment Share")
        st.plotly_chart(fig_pie, use_container_width=True)

    st.subheader("🔎 Ingested Data Origin Matrix")
    st.dataframe(df[['Ingestion_Time', 'Source_Category', 'Exact_Publisher', 'Sentiment', 'Compound_Score', 'Headline_Title']], use_container_width=True)
