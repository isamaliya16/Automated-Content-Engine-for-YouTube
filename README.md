<p align="center"><img src="docs/assets/title_bar.svg" alt="Automated Content Engine for YouTube" width="100%"></p>

<div align="center">

![Status](https://img.shields.io/badge/Status-Live%20API%20test%20pending-D98E04?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

![OpenAI](https://img.shields.io/badge/OpenAI%20API-412991?style=flat-square)
![YouTube](https://img.shields.io/badge/YouTube%20Data%20API-FF0000?style=flat-square&logo=youtube&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white)

**[🚀 Quick Start](#-quick-start)** · **[🧱 Architecture](#-architecture)** · **[🧩 App Guide](#-app-guide)** · **[📂 Structure](#-project-structure)** · **[🔧 Troubleshooting](#-troubleshooting)** · **[❓ FAQ](#-faq)**

</div>

<p align="center"><img src="docs/assets/stat_cards.svg" alt="8 pages, 8 assets, 2 languages, 7 offline tests" width="100%"></p>

## 🧭 Start Here

| I want to... | Go to |
|:---|:---|
| 🚀 Run the app | [Quick Start](#-quick-start) |
| 🧱 See how it works inside | [Architecture](#-architecture) |
| 🧩 Learn each page | [App Guide](#-app-guide) |
| 🔧 Fix an error | [Troubleshooting](#-troubleshooting) |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🎯 About This Project

> Publishing one video often means writing a blog, a description, captions and a translation by hand. This app drafts them all from the video's audio.

<div align="center">

| 1️⃣ Submit | 2️⃣ Generate | 3️⃣ Publish |
|:---:|:---:|:---:|
| Paste a YouTube URL | AI transcribes, writes and translates | Review, edit and download |

</div>

### 🎁 What you get from one video

| Asset | Description |
|:---|:---|
| 📝 Blog post | SEO-friendly Markdown, about 600 words |
| 🔍 SEO pack | YouTube title, description and keywords |
| 📸 Instagram caption | With hashtags |
| 💼 LinkedIn caption | Professional tone |
| 🖼️ Thumbnail | A concept and an image-generation prompt |
| 🇮🇳 Hindi | All of the above translated |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🧱 Architecture

```mermaid
flowchart TB
  U(["👤 User"]) --> UI["🖥️ Streamlit app<br/>app.py"]
  UI --> P["🔁 Pipeline<br/>storage_service"]
  P --> Y["📺 youtube_service"]
  P --> A["🎧 audio_service"]
  P --> T["🗣️ transcription_service"]
  P --> C["✍️ content_service"]
  P --> H["🌐 translation_service"]
  Y -.-> YA[("YouTube Data API")]
  A -.-> DL["yt-dlp + FFmpeg"]
  T -.-> O[("OpenAI API")]
  C -.-> O
  H -.-> O
  P --> DB[("🗄️ SQLite database")]
  UI --> E["📦 export_service<br/>ZIP and files"]
```

### 🔄 Processing pipeline

```mermaid
flowchart TD
  A["🔗 YouTube URL"] --> B{"✅ Valid?"}
  B -- No --> X["⚠️ Show error"]
  B -- Yes --> C["📋 Read metadata"]
  C --> D["🎧 Extract audio<br/>10-minute chunks"]
  D --> E["🗣️ Transcribe"]
  E --> F["✍️ Generate content<br/>JSON checked by Pydantic"]
  F --> G["🌐 Translate to Hindi"]
  G --> H["📦 Review and export"]
```

### 🛡️ Built-in reliability

| Feature | How it works |
|:---|:---|
| 💾 Resume after failure | Each stage is saved; processing again skips finished work |
| 🔂 No duplicate projects | One record per YouTube video ID |
| ♻️ Retries | OpenAI calls and downloads retry; invalid AI output gets up to 3 attempts |
| 🧹 Clean temporary files | Audio is deleted after transcription |
| 🔑 Key safety | Keys come from `.env`, which Git ignores |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🚀 Quick Start

**1. Install**
```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

**2. Create your `.env`**
```bash
copy .env.example .env          # macOS/Linux: cp .env.example .env
```

| Variable | Purpose |
|:---|:---|
| `OPENAI_API_KEY` | 🔑 Required. [Create a key](https://platform.openai.com/api-keys) (paid API) |
| `YOUTUBE_API_KEY` | 🔑 Required. Enable YouTube Data API v3 in [Google Cloud](https://console.cloud.google.com) |
| `TEXT_MODEL` | 🤖 Default `gpt-6-luna` |
| `TRANSCRIBE_MODEL` | 🎙️ Default `gpt-transcribe` |
| `DATABASE_URL` | 🗄️ Default `sqlite:///content.db` |

**3. Run**
```bash
streamlit run app.py
```
Open `http://localhost:8501` and start with a short video that has clear speech.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🧩 App Guide

| Page | What you do there |
|:---|:---|
| 📊 Dashboard | See how many videos were processed and completed |
| ➕ New Project | Paste a URL and watch the progress bar |
| 📜 Transcript | Read, correct and save the transcript |
| 🎨 Content Studio | Edit, save or regenerate each asset |
| 🇮🇳 Hindi Translation | Read the translation, or translate again after edits |
| 📦 Export Center | Download single files or one ZIP |
| 🕘 History | Reopen an earlier project |
| 🔐 Settings | Check or enter API keys |

> [!TIP]
> Saving an edited asset clears the old Hindi version. Open **Hindi Translation** and press **Translate latest content**.

### 📦 Inside the ZIP

```text
transcript.txt
english/   blog.md, seo_title.txt, ... thumbnail_prompt.txt
hindi/     the same files in Hindi
project.json
```

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 📂 Project Structure

```text
yt/
├── app.py                 Streamlit pages and navigation
├── config.py              settings and logging
├── services/              youtube, audio, transcription, content,
│                          translation, storage (pipeline), export
├── database/db.py         SQLAlchemy model and operations
├── prompts/prompts.py     AI prompts
├── utils/helpers.py       URL validation
├── tests/test_core.py     offline tests
├── docs/                  README pictures and make_assets.py
├── generated/             reserved (downloads are built in memory)
├── .streamlit/            light theme
├── .env.example
└── requirements.txt
```

## 🧪 Testing

```bash
python -m pytest
```

The 7 tests cover URL validation and ZIP export. They need no API keys and do **not** test the live AI pipeline.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🔧 Troubleshooting

<details><summary><b>🔑 A key shows "missing"</b></summary>

Check the file is named `.env`, then restart the app.
</details>

<details><summary><b>🎧 Audio download fails</b></summary>

Run `pip install -U yt-dlp`. If it still fails, install [Deno](https://deno.com). YouTube may block downloads from cloud servers.
</details>

<details><summary><b>🤖 Quota or model error</b></summary>

Check OpenAI billing and that your account can use the models in `.env`.
</details>

## ❓ FAQ

<details><summary><b>Can I use PostgreSQL?</b></summary>

The code uses SQLAlchemy, so install `psycopg[binary]` and set `DATABASE_URL=postgresql+psycopg://...`. This has not been tested.
</details>

<details><summary><b>Can I deploy it publicly?</b></summary>

Not as it is. There is no login, so anyone with the link could use your API credit.
</details>

<details><summary><b>Can I process any video?</b></summary>

Use videos you own or have permission to reuse. Live and upcoming videos are not supported.
</details>

## 🔭 Future Scope

- ☁️ Google Drive upload
- 🔗 n8n automation
- 👥 User login
- 🧪 Tests for the AI pipeline

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 👤 Author

<div align="center">

### **Ayush Isamaliya**
*Generative AI · Prompt Engineering · Python · Streamlit*

[![GitHub](https://img.shields.io/badge/GitHuB-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/isamaliya16/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ayush-isamaliya-686533312/)

</div>
