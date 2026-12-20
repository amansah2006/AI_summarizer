import os
from google import genai


def get_client(api_key: str | None = None) -> genai.Client:
    key = api_key or os.getenv("GEMINI_API_KEY")
    if not key:
        raise ValueError("GEMINI_API_KEY missing hai. .env file ya sidebar mein add karo.")
    return genai.Client(api_key=key)


def summarize_news(
    topic: str,
    articles: list[dict],
    language: str = "English",
    api_key: str | None = None,
) -> str:
    client = get_client(api_key)

    formatted_articles = ""
    for i, art in enumerate(articles, 1):
        formatted_articles += (
            f"{i}. Title: {art['title']}\n"
            f"   Source: {art['source']} ({art['published']})\n"
            f"   Snippet: {art['snippet']}\n\n"
        )

    prompt = f"""
You are an expert AI news editor. Summarize the latest news on "{topic}" in {language} based on the articles below.

Format your response cleanly in Markdown:
1. **Top Briefing** (3-4 lines capturing the overall trend/situation)
2. **Key Highlights** (bullet points covering the main stories)
3. **Why It Matters** (1-2 lines on the impact)

Articles:
{formatted_articles}
"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text


def get_demo_data() -> tuple[list[dict], str]:
    """Sample data for testing UI without an API key."""
    demo_articles = [
        {
            "title": "India's AI Startup Ecosystem Sees Record Funding in 2026",
            "link": "https://news.google.com",
            "published": "Today",
            "source": "Tech Daily India",
            "snippet": "Indian AI startups raised record capital this quarter, focusing on regional language models and enterprise automation.",
        },
        {
            "title": "New Open-Source LLMs Make Local Deployment Faster on Laptops",
            "link": "https://news.google.com",
            "published": "Today",
            "source": "AI Weekly",
            "snippet": "Lightweight quantized models are enabling developers to run capable AI assistants directly on consumer hardware.",
        },
    ]
    demo_summary = """
### Top Briefing
AI adoption in India is accelerating rapidly, with strong investor interest in regional language models and practical enterprise tools. Meanwhile, smaller open-source models are making it easier for developers to run AI locally.

### Key Highlights
- **Record AI Funding:** Indian AI startups saw a major funding boost this quarter, especially in vernacular AI.
- **Faster Local Models:** New quantized open-source LLMs run smoothly on regular laptops without expensive GPUs.

### Why It Matters
Lower hardware barriers and stronger local funding mean students and indie developers can build and deploy AI products much faster.
"""
    return demo_articles, demo_summary
