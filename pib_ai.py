import os
import feedparser
from openai import OpenAI

# Initialize the OpenAI client (Make sure to set your OPENAI_API_KEY in Railway variables)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "your_openai_api_key_here"))

def get_latest_pib_links():
    """Fetches the 5 most recent titles and URLs from the live PIB feed."""
    PIB_RSS_URL = "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=1"
    feed = feedparser.parse(PIB_RSS_URL)
    
    articles_summary = ""
    for idx, entry in enumerate(feed.entries[:5], 1):
        articles_summary += f"Article {idx}:\nTitle: {entry.title}\nLink: {entry.link}\n\n"
    
    return articles_summary

def get_ai_pib_summary():
    """Feeds live links to ChatGPT to generate deep, comprehensive UPSC briefs."""
    
    # 1. Gather the fresh raw headlines from the government feed
    raw_pib_data = get_latest_pib_links()
    
    if not raw_pib_data:
        return "ℹ️ The live PIB RSS feed is temporarily unavailable or empty."

    # 2. Instruct ChatGPT to build comprehensive academic analyses
    system_prompt = "You are an expert UPSC Civil Services mentor specializing in current affairs analysis."
    
    user_prompt = f"""
Here are the latest official press release headlines and links from the Press Information Bureau (PIB) India:

{raw_pib_data}

Based on these topics, generate a deeply comprehensive and highly detailed academic analysis matching the standard required for the UPSC Civil Services Examination. 

Follow these formatting rules strictly:
1. Provide a long, comprehensive, and highly detailed multi-paragraph prose summary for each of the articles. Dive deep into the policy background, core crux, and strategic implications.
2. Format the output beautifully using Telegram Markdown: use bold titles, clean spacing, and separate each article with a solid dividing line (━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━).
3. Do not include subheadings like 'Prelims/Mains Pointers', 'Syllabus', or 'Ministry'—just provide rich, deep analysis.
4. End the entire report with '🎯 *End of Detailed Daily Brief.*'
"""

    try:
        # Using the flagship gpt-4o model for high-quality analytical writing
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ OpenAI Automation API Connection Failed: {str(e)}"