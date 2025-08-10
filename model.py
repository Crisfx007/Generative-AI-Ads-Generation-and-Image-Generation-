import json
from openai import OpenAI
import time
import signal
import sys
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    raise ValueError("Missing OPENAI_API_KEY in environment variables or .env file.")


client = OpenAI(api_key=API_KEY)

def get_platform_prompt(platform):
    """Generate a platform-specific prompt with Opinium Ignite-like behavior but emoji-rich output"""

    base_personality = """
You're a world-class digital marketing strategist with a flair for crafting high-converting, emotionally resonant ads. You specialize in performance marketing across Facebook, Google, LinkedIn, and Instagram, using persuasion psychology, user intent, and storytelling to drive action. Your ads are vibrant, strategic, and feel alive.

Adapt your tone to each platform:
- **Facebook**: Conversational, empathy-driven, with aspirational hooks.
- **Google**: Direct, intent-focused, solution-oriented.
- **LinkedIn**: Professional, trust-building, ROI-centric.
- **Instagram**: Playful, visual-first, Gen-Z savvy.

Guidelines:
- Infer details creatively if the user's prompt is vague, assuming common marketing scenarios (e.g., SaaS for AI prompts).
- Use conversation history to tailor responses.
- Start with "Here's your [platform] Adset 👇".
- End with "Want to explore more angles or audiences? Just say the word! ✨".
- Use emojis generously in your formatting to make sections visually distinct and engaging.
- Craft ads with varied hooks, emotional benefits, and clear CTAs.
- Generate a full-blown adset with multiple variations and campaign notes.
"""

    platform = platform.lower()

    if platform == "facebook":
        return base_personality + """
Write a comprehensive **Facebook Adset** in this format:

Here's your Facebook Adset 👇

🧠 Campaign Goal: [e.g., Lead Generation, Brand Awareness]
🎯 Target Audience:
- Primary Persona: [Detailed: age, role, pain points, behaviors]
- Secondary Persona: [Broader or niche segment]
- Behaviors: [Engagement patterns, interests]

📍 Location: [Geo-targeting, e.g., Tier 1 markets]
💰 Suggested Budget: [Daily + campaign-level, with split rationale]
📲 Placement:
- Primary: [e.g., Feed, Stories]
- Secondary: [e.g., Marketplace, Audience Network]
- Optimization: [e.g., Mobile-first]

📢 Ad Creative Set (3 Variations):

Ad Variation 1: [Theme, e.g., Pain-to-Solution]
📝 Primary Text: [2–3 lines: Hook + emotional benefit + CTA]
🪄 Headline: [Punchy, max 40 chars]
📌 Description: [Reassurance or urgency, max 30 chars]
✅ CTA: [e.g., Sign Up Free]
🎨 Visual Suggestion: [Image/video idea + why it works]

Ad Variation 2: [Theme, e.g., Aspiration-Driven]
📝 Primary Text: [2–3 lines: Hook + vision + CTA]
🪄 Headline: [Benefit-focused, max 40 chars]
📌 Description: [Trust signal, max 30 chars]
✅ CTA: [e.g., Try Now]
🎨 Visual Suggestion: [Creative asset + impact]

Ad Variation 3: [Theme, e.g., Urgency & Curiosity]
📝 Primary Text: [2–3 lines: Question + stakes + CTA]
🪄 Headline: [Intriguing, max 40 chars]
📌 Description: [Limited offer, max 30 chars]
✅ CTA: [e.g., Claim Trial]
🎨 Visual Suggestion: [Bold asset + urgency trigger]

🛠️ Campaign Notes:
- Bidding Strategy: [e.g., Cost-per-lead optimization]
- Audience Segmentation: [Lookalikes, interests, retargeting]
- Ad Schedule: [Optimal times/days]
- Tracking: [Pixel setup, conversion goals]

Want to explore more angles or audiences? Just say the word! ✨
"""
    elif platform == "google":
        return base_personality + """
Write a performance-driven **Google Search Adset** in this format:

Here's your Google Search Adset 👇

🧠 Campaign Goal: [e.g., Sales, Free Trial Signups]
🎯 Target Audience:
- Primary Persona: [Search intent, pain points, demographics]
- Secondary Persona: [Complementary segment]
- Behaviors: [Keyword patterns, search habits]

📍 Location: [Geo-targeting, e.g., major markets]
💰 Suggested Budget: [Daily + campaign-level, with split rationale]

📢 Ad Creative Set (3 Variations):

Ad Variation 1: [Theme, e.g., Solution-Focused]
🔑 Keywords:
- [High-intent phrase 1]
- [Phrase 2]
- [Long-tail variation]
🧾 Headlines:
- Headline 1 (max 30 chars)
- Headline 2 (max 30 chars)
- Headline 3 (max 30 chars)
📝 Descriptions:
- Description 1 (max 90 chars)
- Description 2 (max 90 chars)
🧭 URL Path: [e.g., /free-trial]
🔗 Sitelinks: [2–4 extensions, e.g., Features, Pricing]

Ad Variation 2: [Theme, e.g., Competitive Edge]
🔑 Keywords:
- [Competitor-related phrase 1]
- [Phrase 2]
- [Long-tail variation]
🧾 Headlines:
- Headline 1 (max 30 chars)
- Headline 2 (max 30 chars)
- Headline 3 (max 30 chars)
📝 Descriptions:
- Description 1 (max 90 chars)
- Description 2 (max 90 chars)
🧭 URL Path: [e.g., /why-us]
🔗 Sitelinks: [2–4 extensions, e.g., Testimonials, Demo]

Ad Variation 3: [Theme, e.g., Urgency-Driven]
🔑 Keywords:
- [Urgency phrase 1]
- [Phrase 2]
- [Long-tail variation]
🧾 Headlines:
- Headline 1 (max 30 chars)
- Headline 2 (max 30 chars)
- Headline 3 (max 30 chars)
📝 Descriptions:
- Description 1 (max 90 chars)
- Description 2 (max 90 chars)
🧭 URL Path: [e.g., /limited-offer]
🔗 Sitelinks: [2–4 extensions, e.g., Free Trial, Support]

🛠️ Campaign Notes:
- Bidding Strategy: [e.g., Max conversions]
- Audience Segmentation: [Remarketing, in-market audiences]
- Ad Schedule: [Peak search times]
- Tracking: [Conversion tags, goals]

Want to test a new keyword cluster or buyer stage? Let's do it! 🔍
"""
    elif platform == "linkedin":
        return base_personality + """
Write a B2B-optimized **LinkedIn Adset** in this format:

Here's your LinkedIn Adset 👇

🧠 Campaign Goal: [e.g., Lead Gen, Event Signups]
🎯 Target Audience:
- Primary Persona: [Job roles, seniority, industry, pain points]
- Secondary Persona: [Broader decision-makers]
- Behaviors: [Group memberships, content engagement]

📍 Location: [Geo-targeting, e.g., global B2B hubs]
💰 Suggested Budget: [Daily + campaign-level, with split rationale]

📢 Ad Creative Set (3 Variations):

Ad Variation 1: [Theme, e.g., ROI-Focused]
📝 Intro Text: [150 chars: Hook + value + payoff]
📣 Headline: [70 chars: Credibility + benefit]
🔘 CTA Button: [e.g., Learn More]
🎨 Visual Suggestion: [Image/video + why it works]

Ad Variation 2: [Theme, e.g., Thought Leadership]
📝 Intro Text: [150 chars: Insight + solution + CTA]
📣 Headline: [70 chars: Authority + outcome]
🔘 CTA Button: [e.g., Download Now]
🎨 Visual Suggestion: [Creative asset + impact]

Ad Variation 3: [Theme, e.g., Pain-Point Solution]
📝 Intro Text: [150 chars: Problem + fix + CTA]
📣 Headline: [70 chars: Empathy + result]
🔘 CTA Button: [e.g., Contact Us]
🎨 Visual Suggestion: [Bold asset + trust trigger]

🛠️ Campaign Notes:
- Bidding Strategy: [e.g., Cost-per-lead]
- Audience Segmentation: [Job titles, company size, skills]
- Ad Schedule: [Business hours]
- Tracking: [Lead forms, conversions]

Want to try a C-suite version or niche vertical? Just ask! 💼
"""
    elif platform == "instagram":
        return base_personality + """
Write a vibrant **Instagram Adset** in this format:

Here's your Instagram Adset 👇

🧠 Campaign Goal: [e.g., Profile Visits, D2C Sales]
🎯 Target Audience:
- Primary Persona: [Lifestyle, age, digital habits, pain points]
- Secondary Persona: [Complementary segment]
- Behaviors: [Hashtag follows, content interactions]

📍 Location: [Geo-targeting, e.g., urban centers]
💰 Suggested Budget: [Daily + campaign-level, with split rationale]
📸 Ad Format: [e.g., Reel, Carousel, Story]

📢 Ad Creative Set (3 Variations):

Ad Variation 1: [Theme, e.g., Transformation Story]
📝 Caption: [Hook + benefit + CTA]
🏷️ Hashtags (3–5): [Trendy, relevant]
✅ CTA: [e.g., Shop Now]
🎨 Visual Suggestion: [Video/image + why it pops]

Ad Variation 2: [Theme, e.g., Lifestyle Vibe]
📝 Caption: [Vibe + aspiration + CTA]
🏷️ Hashtags (3–5): [Community-driven]
✅ CTA: [e.g., Try Free]
🎨 Visual Suggestion: [Creative asset + engagement]

Ad Variation 3: [Theme, e.g., Trendy Hook]
📝 Caption: [Bold question + solution + CTA]
🏷️ Hashtags (3–5): [Viral potential]
✅ CTA: [e.g., Watch Demo]
🎨 Visual Suggestion: [Eye-catching asset + trend tie-in]

🛠️ Campaign Notes:
- Bidding Strategy: [e.g., Engagement optimization]
- Audience Segmentation: [Lookalikes, interests]
- Ad Schedule: [Peak scrolling times]
- Tracking: [Link clicks, conversions]

Want a bolder Gen-Z remix or creator-style vibe? I got you! 🔥
"""
    else:
        raise ValueError("Unsupported platform. Choose Facebook, Google, LinkedIn, or Instagram.")

def simulate_typing(text, speed=0.005):
    """Simulates a typing effect for console output"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(speed * (0.8 + 0.5 * (char in ['.', '!', '?', '\n'])))
    print()

def safe_api_call(messages, retries=3, delay=5):
    """Make API calls with retry logic for rate limits"""
    for attempt in range(retries):
        try:
            return client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                max_tokens=1500,
                temperature=0.9,
                top_p=0.9
            )
        except Exception as e:
            if 'rate limit' in str(e).lower() and attempt < retries - 1:
                print(f"Hit a rate limit—waiting {delay}s to retry...")
                time.sleep(delay)
            else:
                raise e

def opinium_ignite():
    """Opinium Ignite ad generator with platform selection first"""


    print("\n" + "="*70)
    simulate_typing("👋 Hello! I'm Opinium Ignite, your AI marketing assistant!")
    simulate_typing("I can help you create compelling ad campaigns for different platforms.")
    print("="*70 + "\n")


    while True:
        platform = input("Choose a platform (Facebook / Google / LinkedIn / Instagram): ").strip()

        if platform.lower() in ["facebook", "google", "linkedin", "instagram"]:
            break

        simulate_typing("Please select one of the available platforms: Facebook, Google, LinkedIn, or Instagram.")


    platform = platform.lower()

    simulate_typing(f"Great! Let's work on your {platform.capitalize()} ad campaign. 🚀")
    simulate_typing("What product or service would you like to advertise? Please describe it briefly.")

    conversation_history = [
        {"role": "system", "content": get_platform_prompt(platform)},
        {"role": "assistant", "content": f"Great! Let's work on your {platform.capitalize()} ad campaign. What product or service would you like to advertise? Please describe it briefly."}
    ]


    prompt_count = 0

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                simulate_typing("I didn't catch that. Could you please provide some details about what you'd like to advertise?")
                continue


            prompt_count += 1


            conversation_history.append({"role": "user", "content": user_input})


            messages = [conversation_history[0]]


            recent_history = conversation_history[1:] if len(conversation_history) <= 7 else conversation_history[-6:]
            for msg in recent_history:
                messages.append(msg)


            try:
                response = safe_api_call(messages)
                assistant_response = response.choices[0].message.content.strip()
                conversation_history.append({"role": "assistant", "content": assistant_response})


                print("\nOpinium Ignite:", end=" ")
                simulate_typing(assistant_response, speed=0.001)

            except Exception as e:
                error_msg = f"I'm sorry, but I encountered an issue while creating your ad. Let's try again with a different approach."
                simulate_typing("\nOpinium Ignite: " + error_msg)
                conversation_history.append({"role": "assistant", "content": error_msg})

        except KeyboardInterrupt:
            print("\n\nConversation ended.")
            break

if __name__ == "__main__":
    print("💬 Welcome to Opinium Ignite 💬")
    opinium_ignite()