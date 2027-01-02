<p align="center"><img src="docs/assets/title_bar.svg" alt="TubeMind: Automated Content Engine for YouTube" width="100%"></p>

<div align="center">

![Status](https://img.shields.io/badge/Status-In%20development-D98E04?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square)
![Gemini](https://img.shields.io/badge/Gemini-1A73E8?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square)
![ChromaDB](https://img.shields.io/badge/ChromaDB-5B4BC4?style=flat-square)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white)

**[🎯 About](#-about-this-project)** · **[🎬 Walkthrough](#-video-walkthrough)** · **[✨ Features](#-features)** · **[📸 Screenshots](#-screenshots)** · **[🚀 Quick Start](#-quick-start)** · **[🧱 Architecture](#-architecture)** · **[☁️ Deploy](#-deploy-on-streamlit-cloud)** · **[🔧 Troubleshooting](#-troubleshooting)** · **[❓ FAQ](#-faq)**

</div>

<p align="center"><img src="docs/assets/stat_cards.svg" alt="9 app pages, 8 content assets, 3 AI providers, 11 offline tests" width="100%"></p>

## 🧭 Start Here

| I want to... | Go to |
|:---|:---|
| 🚀 Run the app | [Quick Start](#-quick-start) |
| 🧩 Learn each page | [App Guide](#-app-guide) |
| 🧱 See how it works inside | [Architecture](#-architecture) |
| ☁️ Put it online | [Deploy](#-deploy-on-streamlit-cloud) |
| 🔧 Fix an error | [Troubleshooting](#-troubleshooting) |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🎯 About This Project

**TubeMind** is an automated content engine for YouTube. Paste one link, and the same video powers a chatbot, study tools, ready-to-edit posts, translations and downloads.

<div align="center">

| 1️⃣ Submit | 2️⃣ Understand | 3️⃣ Create | 4️⃣ Publish |
|:---:|:---:|:---:|:---:|
| Paste a YouTube URL | Transcribe and chat | Generate and translate | Review, edit and download |

</div>

## ❓ Problem Statement

- **Reusing a video is slow.** A blog, description, captions and translation are usually written by hand.
- **Finding one detail is hard.** You have to scrub through the whole video.
- **Learning from long videos takes effort.** There are no ready notes, quizzes or chapters.
- **Depending on one AI service is risky.** A quota or key problem can stop the work.

TubeMind drafts the content from the video's audio, answers questions with timestamps and supports three AI providers.

## 🎬 Video Walkthrough

> Video link coming soon.
<!-- Replace the line above with: [▶️ Watch the walkthrough](YOUR_VIDEO_LINK) -->

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## ✨ Features

| Area | What you get |
|:---|:---|
| 🔗 One link | Paste once; every page uses the same video and its title |
| 💬 Video chat | Retrieval-augmented (RAG) answers, follow-up questions, source passages with **Play from** buttons, saved chats, chat download |
| 📚 Learn | Full summary, suggested questions, quiz with flashcards, mind map |
| 🎬 Creator tools | Chapters and Shorts finder as clickable timelines, SRT subtitles, X thread, email newsletter, Shorts script |
| ✍️ Content studio | Preview, edit, save or regenerate each asset |
| 🌐 Languages | Hindi, plus Gujarati, Marathi, Bengali, Tamil, Telugu and Spanish |
| 🤖 AI providers | OpenAI (default), Gemini or Groq, with optional automatic fallback |
| 🔐 Privacy | Keys typed in Settings stay in your session; optional Google login or app password |

### 🎁 Content generated for every video

| Asset | Description |
|:---|:---|
| 📝 Blog post | SEO-friendly Markdown, about 600 words |
| 🔍 SEO title | YouTube title, at most 100 characters |
| 📄 SEO description | YouTube description |
| 🏷️ Keywords | 10-15 keywords |
| 📸 Instagram caption | With hashtags |
| 💼 LinkedIn caption | Professional tone |
| 🖼️ Thumbnail concept | Layout, subject and overlay text |
| 🎨 Thumbnail prompt | For an image generator |

All eight are also translated into Hindi.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 📸 Screenshots

The screenshots use sample data, not real AI output.

### New project: paste one link

![New project: paste one link](docs/screenshots/1-new-project.png)

### Chat with the video

![Chat with the video](docs/screenshots/2-video-chat.png)

### Chapters timeline

![Chapters timeline](docs/screenshots/3-chapters.png)

### Content studio

![Content studio](docs/screenshots/4-content-studio.png)

### Downloads

![Downloads](docs/screenshots/5-downloads.png)

### Settings

![Settings](docs/screenshots/6-settings.png)

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🚀 Quick Start

You need Python 3.10+ and an API key for OpenAI, Gemini or Groq.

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
| `PROVIDER` | `OpenAI` (default), `Gemini` or `Groq` |
| `OPENAI_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY` | 🔑 Only the selected provider's key is needed |
| `TEXT_MODEL`, `GEMINI_MODEL`, `GROQ_MODEL` | 🤖 Chat and writing model |
| `TRANSCRIBE_MODEL`, `GROQ_STT_MODEL` | 🎙️ Speech to text for OpenAI and Groq |
| `EMBED_MODEL`, `GEMINI_EMBED_MODEL` | 🔎 Search embeddings |
| `YOUTUBE_API_KEY` | Optional; adds more video details |
| `FALLBACK` | `on` (default) or `off` |
| `APP_PASSWORD` | Optional password for the whole app |
| `CHROMA_DIR` | Default `chroma_db` |
| `DATABASE_URL` | 🗄️ Default `sqlite:///content.db` |

**3. Run**
```bash
streamlit run app.py
```
Open `http://localhost:8501` and start with a short video that has clear speech.

### 🤖 Providers

| Provider | Chat default | Speech to text | Embeddings | Timestamps |
|:---|:---|:---|:---|:---|
| OpenAI | `gpt-6-luna` | `gpt-transcribe` | `text-embedding-3-large` | About 30 seconds |
| Gemini | `gemini-3.8-flash` | `gemini-3.8-flash` | `gemini-embedding-2` | About 30 seconds |
| Groq | `openai/gpt-oss-120b` | `whisper-large-v3-turbo` | Chroma local model | From the speech model |

Use **Settings → Test key and load models** to see the models your key can use. Fallback covers writing and chat answers; transcription and search stay on the selected provider.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🧩 App Guide

| Page | What you do there |
|:---|:---|
| 🎬 New project | Paste a URL and watch the progress bar; the page then takes the video's title |
| 💬 Video chat | Ask questions, replay sources, manage saved chats |
| ✨ Learn and create | Summary, quiz, mind map, chapters, Shorts tools, subtitles, languages |
| 📜 Transcript | Read, correct and save the transcript |
| ✍️ Content studio | Preview, edit or regenerate each asset |
| 🌐 Hindi | Read the translation, or translate again after edits |
| 📦 Downloads | Download single files or one ZIP |
| 🗂️ My projects | Reopen or delete earlier projects |
| ⚙️ Settings | Choose provider, key, model and fallback |

> [!TIP]
> Saving an edited asset clears the old Hindi version. Open **Hindi** and press **Translate latest content**.

> [!NOTE]
> Editing the transcript removes its timestamps. **Add timestamps** transcribes the audio again and replaces your edits.

### 📦 Inside the ZIP

```text
transcript.txt
english/   blog.md, seo_title.txt, ... thumbnail_prompt.txt
hindi/     the same files in Hindi
project.json
```

Results from **Learn and create** are downloaded from that page, not from the ZIP.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🧱 Architecture

```mermaid
flowchart TB
  U(["👤 User"]) --> UI["🖥️ Streamlit app"]
  UI --> P["🔁 Pipeline: storage_service"]
  UI --> CH["💬 Chat: rag_service"]
  UI --> I["✨ Tools: insights"]
  P --> A["🎧 yt-dlp + FFmpeg"]
  P --> L["🤖 llm: OpenAI, Gemini, Groq"]
  CH --> L
  I --> L
  CH --> V[("Chroma")]
  P --> V
  P --> DB[("🗄️ SQLite")]
  I --> DB
  CH --> DB
```

### 🔄 Processing pipeline

```mermaid
flowchart TD
  A["🔗 YouTube URL"] --> B{"✅ Valid?"}
  B -- No --> X["⚠️ Show error"]
  B -- Yes --> C["📋 Read video title"]
  C --> D["🎧 Extract audio"]
  D --> E["🗣️ Transcribe with timestamps"]
  E --> S["🔎 Build search index"]
  S --> F["✍️ Generate content, checked by Pydantic"]
  F --> G["🌐 Translate to Hindi"]
  G --> H["📦 Chat, review and export"]
```

### 🛡️ Built-in reliability

| Feature | How it works |
|:---|:---|
| 💾 Resume after failure | Each stage is saved; **Continue processing** skips finished work |
| 🔂 No duplicate projects | One record per video ID for each user |
| ♻️ Retries | AI calls and downloads retry; invalid content gets up to 3 attempts |
| 🔁 Fallback | Another provider with a key is tried if writing or answering fails |
| 🧹 Clean temporary files | Audio is deleted after transcription |
| 🔑 Key safety | `.env` and `secrets.toml` are ignored by Git |

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## ☁️ Deploy on Streamlit Cloud

1. Push the project to GitHub without `.env` or `secrets.toml`.
2. At [share.streamlit.io](https://share.streamlit.io), select the repository and set the main file to `app.py`. `packages.txt` installs FFmpeg.
3. For Google login, create a Web OAuth client in [Google Cloud](https://console.cloud.google.com) with the redirect URI `https://YOUR-APP.streamlit.app/oauth2callback`.
4. Paste the values from `.streamlit/secrets.toml.example` into the app's **Secrets**.

> [!WARNING]
> Do not put your own AI keys in Secrets: every visitor would use them. Without Google login, all visitors share projects and chats, even with `APP_PASSWORD`.

> [!NOTE]
> Cloud storage is temporary, and YouTube may block audio downloads from cloud servers. Google login has not yet been tested with real credentials.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 📂 Project Structure

```text
├── app.py                 pages and navigation
├── config.py              settings and logging
├── services/              youtube, audio, transcription, content, translation,
│                          storage (pipeline), export, llm, rag_service,
│                          insights, timing
├── ui/                    theme, chat page, output display
├── database/db.py         projects, chats and saved results
├── prompts/prompts.py     AI prompts
├── utils/helpers.py       URL validation
├── tests/                 offline tests
├── docs/                  README pictures and screenshots
├── .streamlit/            theme and secrets example
├── packages.txt
└── requirements.txt
```

## 🧪 Testing

```bash
python -m pytest
```

The 11 tests cover URL validation, ZIP export, search indexing, app startup, timestamps, timeline parsing and saved results. They need no API keys and do **not** test live AI calls.

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 🔧 Troubleshooting

<details><summary><b>🔑 A key shows "missing"</b></summary>

Check that the selected provider matches the key. After editing `.env`, restart the app.
</details>

<details><summary><b>🎧 Audio download fails</b></summary>

Run `pip install -U yt-dlp`. If it still fails, install [Deno](https://deno.com). YouTube may block downloads from cloud servers.
</details>

<details><summary><b>🤖 Quota or model error</b></summary>

Check billing or rate limits, choose another model or provider in **Settings**, then select **Continue processing**.
</details>

<details><summary><b>🕒 No chapters or subtitles</b></summary>

Open **Learn and create**, choose the tool and select **Add timestamps**.
</details>

## ❓ FAQ

<details><summary><b>Can I use PostgreSQL?</b></summary>

Without login, set `DATABASE_URL=postgresql+psycopg://...` after installing `psycopg[binary]`. This has not been tested. With login, each user gets a local SQLite file.
</details>

<details><summary><b>Can I deploy it publicly?</b></summary>

Use Google login so that each user has separate data. See [Deploy](#-deploy-on-streamlit-cloud).
</details>

<details><summary><b>Can I process any video?</b></summary>

Use videos you own or have permission to reuse. Live and upcoming videos are not supported.
</details>

## 🔭 Future Scope

- ☁️ Google Drive upload
- 🔗 n8n automation
- 🗄️ Permanent cloud database
- 🧪 Tests with live AI providers

<p align="center"><img src="docs/assets/divider.svg" alt="" width="100%"></p>

## 👤 Author

<div align="center">

### **Ayush Isamaliya**
*Generative AI · Prompt Engineering · Python · Streamlit*

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/isamaliya16/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ayush-isamaliya-686533312/)

</div>
