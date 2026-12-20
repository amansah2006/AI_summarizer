import streamlit as st
from dotenv import load_dotenv
from src.news_fetcher import fetch_news
from src.summarizer import summarize_news, get_demo_data

load_dotenv()

st.set_page_config(page_title="AI News Summarizer", page_icon="📰", layout="wide")
st.title("📰 AI News Summarizer")
st.caption("Kisi bhi topic ki latest news fetch karo aur Gemini AI se instant summary pao.")

# Sidebar settings
with st.sidebar:
    st.header("Settings")
    demo_mode = st.toggle("Demo Mode (No API Key)", value=False)
    api_key_input = st.text_input("Gemini API Key (optional if in .env)", type="password")
    languages = [
        "English",
        "Hinglish",
        "Hindi (हिन्दी)",
        "Bengali (বাংলা)",
        "Marathi (मराठी)",
        "Tamil (தமிழ்)",
        "Telugu (తెలుగు)",
        "Gujarati (ગુજરાતી)",
        "Punjabi (ਪੰਜਾਬੀ)",
        "Urdu (اردو)",
        "Kannada (ಕನ್ನಡ)",
        "Malayalam (മലയാളം)",
        "Spanish (Español)",
        "French (Français)",
        "German (Deutsch)",
        "Japanese (日本語)",
        "Korean (한국어)",
        "Arabic (العربية)",
        "Other (Custom)",
    ]
    selected_lang = st.selectbox("Summary Language", languages)
    if selected_lang == "Other (Custom)":
        language = st.text_input("Type any language", placeholder="e.g., Bhojpuri, Russian, Italian...") or "English"
    else:
        language = selected_lang
    max_articles = st.slider("Number of Articles", 3, 10, 5)

topic = st.text_input(
    "Enter a News Topic",
    placeholder="e.g., Artificial Intelligence, Indian Startups, Cricket, Tech...",
)

if st.button("Summarize News", type="primary"):
    if demo_mode:
        articles, summary = get_demo_data()
        st.session_state["articles"] = articles
        st.session_state["summary"] = summary
        st.success("Demo news loaded!")
    elif not topic.strip():
        st.warning("Pehle koi topic likho.")
    else:
        try:
            with st.spinner(f"'{topic}' ki latest news fetch ho rahi hai..."):
                articles = fetch_news(topic, max_articles=max_articles)
            with st.spinner("Gemini AI summary bana raha hai..."):
                summary = summarize_news(
                    topic,
                    articles,
                    language=language,
                    api_key=api_key_input or None,
                )
            st.session_state["articles"] = articles
            st.session_state["summary"] = summary
            st.success("Summary ready hai!")
        except Exception as e:
            st.error(f"Error: {e}")

# Show Results
if "summary" in st.session_state:
    tab1, tab2 = st.tabs(["✨ AI Summary", "🔗 Source Articles"])

    with tab1:
        st.markdown(st.session_state["summary"])
        st.download_button(
            label="⬇️ Download Summary (.md)",
            data=st.session_state["summary"],
            file_name="news_summary.md",
            mime="text/markdown",
        )

    with tab2:
        for art in st.session_state["articles"]:
            st.markdown(f"**[{art['title']}]({art['link']})**")
            st.caption(f"{art['source']} • {art['published']}")
            st.divider()
