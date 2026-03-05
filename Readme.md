# 🗞️ Daily News Reporter

A Python-based automated news summarization and publishing tool that fetches news from multiple sources, summarizes it using AI, and publishes it to WordPress or saves it as a local HTML file with text-to-speech functionality.

---

## 🧰 Tech Stack

| Layer                | Tool                                   | Cost         |
|----------------------|----------------------------------------|--------------|
| **News Fetching**    | NewsAPI.org (100 req/day) + RSS feeds | Free         |
| **AI Summarization** | Groq API — Llama 3.3 70B              | Free tier    |
| **Publishing**       | WordPress REST API                    | Free (your account) |
| **Text-to-Speech**   | Browser Web Speech API                | Free, built-in |
| **Scheduling (auto)**| Windows Task Scheduler / Mac launchd  | Free, built-in |
| **Manual trigger**   | Python CLI script                     | Free         |
| **Language**         | Python 3.11+                         | Free         |

---

## 🏗️ Architecture

```plaintext
┌─────────────────────────────────────────────────────┐
│              TRIGGER LAYER                          │
│  ┌─────────────────┐    ┌─────────────────────┐    │
│  │ Task Scheduler  │    │  python [run.py]      │    │
│  │ 7:00 AM daily   │    │  (manual anytime)    │    │
│  └────────┬────────┘    └──────────┬──────────┘    │
└───────────┼──────────────────────────┼──────────────┘
            └──────────┬───────────────┘
                       ▼
┌─────────────────────────────────────────────────────┐
│              FETCH LAYER                            │
│                                                     │
│  NewsAPI.org          RSS Feeds (feedparser)        │
│  ┌─────────────┐      ┌─────────────────────────┐  │
│  │World News   │      │ BBC · Reuters · TOI      │  │
│  │Fortune 500  │  +   │ TechCrunch · Statesman   │  │
│  │Markets/Imm. │      │ WSJ · NYT · TheHindu     │  │
│  │India Natl   │      │ Verge · CNBC             │  │
│  │USA/TX/Austin│      └─────────────────────────┘  │
│  │GenAI & LLMs │                                    │
│  └─────────────┘                                    │
└─────────────────────────────┬───────────────────────┘
                              ▼
┌─────────────────────────────────────────────────────┐
│              SUMMARIZE LAYER                        │
│                                                     │
│   Groq API  ──►  Llama 3.3 70B                     │
│                                                     │
│   Per category:                                     │
│   raw headlines → broadcast-style 250-word brief    │
│   6 categories = 6 Groq calls (~10 sec total)       │
└─────────────────────────────┬───────────────────────┘
                              ▼
┌─────────────────────────────────────────────────────┐
│              OUTPUT LAYER                           │
│                                                     │
│  ┌──────────────────────┐  ┌──────────────────────┐ │
│  │  WordPress REST API  │  │  Local HTML File     │ │
│  │                      │  │                      │ │
│  │  Auto-publishes post │  │  briefing_2025-03-03 │ │
│  │  with all 6 sections │  │  .html               │ │
│  │  as structured HTML  │  │                      │ │
│  └──────────────────────┘  └──────────┬───────────┘ │
└────────────────────────────────────────┼────────────┘
                                         ▼
┌─────────────────────────────────────────────────────┐
│              TEXT-TO-SPEECH LAYER                   │
│                                                     │
│   Browser Web Speech API (Chrome / Safari)          │
│   ▶ Play  ⏸ Pause  ⏹ Stop  🔊 Speed control       │
│   Stitches all 6 summaries into one audio stream    │
└─────────────────────────────────────────────────────┘
```
---

## 🔑 API Keys You Need (all free)

| Service   | Where to Get                                   | Free Limit                |
|-----------|-----------------------------------------------|---------------------------|
| Groq      | [console.groq.com](https://console.groq.com)  | ~14,400 req/day on free   |
| NewsAPI   | [newsapi.org/register](https://newsapi.org/register) | 100 req/day              |
| WordPress | Your WP Admin → Users → Application Passwords | Unlimited                 |

---

## ⚙️ Scheduling Setup

### Mac
Add to `crontab -e`:
```bash
0 7 * * * cd ~/daily-news && python [run.py]
```
