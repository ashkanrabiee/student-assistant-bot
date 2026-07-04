<div align="center">

# 🎓 Smart Student Bot

### Persian Telegram Bot for University Students

**Persian / [فارسی](#فارسی)**

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![aiogram](https://img.shields.io/badge/aiogram-3.12+-0088CC?style=for-the-badge&logo=telegram&logoColor=white)](https://aiogram.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://postgresql.org)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

A bilingual (Persian/English) Telegram bot that helps university students manage their academic life — schedules, assignments, exams, study tracking, notes, and AI-powered features.

![Bot Demo](https://img.shields.io/badge/Try%20it%20now-@atudentsahand__bot-blue?style=for-the-badge&logo=telegram)

</div>

---

## 📖 Description

Smart Student Bot is a comprehensive academic assistant built for university students. It provides a rich set of tools to organize courses, track schedules, manage assignments and exams, monitor study time, store notes, and leverage AI for summarization and Q&A — all from within Telegram.

** bilingual interface** — Every message, button, and prompt is displayed in both **Persian (فارسی)** and **English**, making it accessible to a wider audience.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📋 **Daily Schedule** | View today's classes with times, professors, and room numbers |
| 📅 **Weekly Schedule** | See the full week's timetable at a glance |
| 📚 **Course Management** | Add, edit, and delete courses with professor and room info |
| 📝 **Assignment Tracker** | Track assignments with deadlines and completion status |
| 🎓 **Exam Manager** | Log exams with dates, locations, and countdown timers |
| ⏱️ **Study Timer** | Start/stop study sessions with per-course tracking |
| 📊 **Study Reports** | Daily and weekly study time reports with course breakdowns |
| 📁 **Notes (PDF)** | Upload, organize, and search PDF notes by course |
| 🤖 **AI Chat** | Free-form chat with AI (Llama 3 via OpenRouter) |
| 📋 **AI Summarizer** | Auto-summarize uploaded PDF notes |
| 🃏 **AI Flashcards** | Generate flashcards from notes for review |
| 📝 **AI Quiz** | Create multiple-choice quizzes from study material |
| ❓ **AI Q&A** | Ask questions about your uploaded notes |
| 🔔 **Smart Reminders** | Automated reminders for classes, exams, and assignments |
| 🌅 **Daily Summary** | Morning schedule overview sent automatically |
| ⚙️ **Settings** | Profile management and notification preferences |
| 🛡️ **Anti-Spam** | Rate limiting to prevent abuse |
| 👨‍💼 **Admin Panel** | Broadcast messages, view user stats |

---

## 🖼️ Screenshots

<div align="center">

| Main Menu (Inline Buttons) | AI Features | Registration |
|:--:|:--:|:--:|
| `📋 📅 📚 📝` | `💬 Chat / 📋 Summary` | ` bilingual prompts` |

</div>

---

## 🚀 Demo

Try the bot directly on Telegram: **[@atudentsahand_bot](https://t.me/atudentsahand_bot)**

1. Send `/start` to begin
2. Complete the bilingual registration (name, university, major, semester)
3. Explore the inline menu buttons
4. Try **🤖 AI Features** → **💬 Chat with AI** for free-form conversation

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Language** | Python 3.12+ |
| **Bot Framework** | [aiogram 3.x](https://aiogram.dev) |
| **Database** | PostgreSQL 16 (async via asyncpg) |
| **ORM** | SQLAlchemy 2.0 (async) |
| **Migrations** | Alembic |
| **Cache/Queue** | Redis 7 |
| **Task Queue** | Celery (Redis backend) |
| **Scheduler** | APScheduler 3.x |
| **AI Provider** | OpenRouter (Llama 3 8B — free tier) |
| **Settings** | pydantic-settings |
| **Validation** | Pydantic v2 |
| **PDF Processing** | PyPDF2 |
| **Containerization** | Docker + Docker Compose |

---

## 🏗️ Architecture Overview

```mermaid
graph TB
    User["👤 Telegram User"] --> Bot["🤖 aiogram Bot"]
    Bot --> MW["🔧 Middlewares"]
    MW --> Log["📝 Logging"]
    MW --> DB["🗄️ DB Session"]
    MW --> Spam["🛡️ Anti-Spam"]
    MW --> Auth["🔐 Registration Check"]
    Auth --> Router["📡 Routers"]
    Router --> Start["/start & Menu"]
    Router --> Schedule["📅 Schedule"]
    Router --> Assignment["📝 Assignments"]
    Router --> Exam["🎓 Exams"]
    Router --> Study["⏱️ Study Timer"]
    Router --> Notes["📁 Notes/PDF"]
    Router --> AI["🤖 AI Features"]
    Router --> Notify["🔔 Notifications"]
    Router --> Admin["👨‍💼 Admin"]
    Start --> Service["⚙️ Service Layer"]
    Schedule --> Service
    Assignment --> Service
    Exam --> Service
    Study --> Service
    Notes --> Service
    AI --> OpenRouter["🌐 OpenRouter API"]
    Service --> Repo["📦 Repositories"]
    Repo --> DBEngine["🐘 PostgreSQL"]
    Bot --> Scheduler["⏰ APScheduler"]
    Scheduler --> Jobs["📋 Reminder Jobs"]
    Jobs --> Bot
```

---

## 📁 Project Structure

```
smart-student-bot/
├── 🐳 docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── 🗄️ alembic/                  # Database migrations
├── 🤖 bot/
│   ├── __init__.py
│   ├── main.py                  # Entry point
│   ├── config.py                # Settings (pydantic-settings)
│   ├── database/                # Engine & session management
│   │   ├── engine.py
│   │   └── base.py
│   ├── models/                  # SQLAlchemy models
│   │   ├── user.py
│   │   ├── course.py
│   │   ├── class_schedule.py
│   │   ├── assignment.py
│   │   ├── exam.py
│   │   ├── study_session.py
│   │   ├── pdf_document.py
│   │   ├── flashcard.py
│   │   ├── quiz.py
│   │   └── notification.py
│   ├── repositories/            # Data access layer
│   │   ├── user_repo.py
│   │   ├── course_repo.py
│   │   └── ...
│   ├── services/                # Business logic layer
│   │   └── base.py
│   ├── handlers/                # Route handlers
│   │   ├── start.py             # /start, registration, menu callbacks
│   │   ├── schedule.py          # Course & schedule management
│   │   ├── assignment.py        # Assignment CRUD
│   │   ├── exam.py              # Exam management
│   │   ├── study.py             # Study timer & reports
│   │   ├── notes.py             # PDF upload & management
│   │   ├── ai_features.py       # AI chat, summarize, flashcards, quiz
│   │   ├── notifications.py     # Settings & notification toggle
│   │   └── admin.py             # Admin panel
│   ├── keyboards/               # Keyboard builders
│   │   ├── reply.py             # Reply + inline keyboards
│   │   └── inline.py            # Inline keyboards
│   ├── middlewares/              # Middleware stack
│   │   ├── logging_mw.py
│   │   ├── db_session.py
│   │   └── anti_spam.py
│   ├── filters/                  # Message filters
│   │   ├── is_admin.py
│   │   └── is_registered.py
│   ├── states/                   # FSM states
│   │   ├── schedule_states.py
│   │   ├── assignment_states.py
│   │   ├── exam_states.py
│   │   ├── study_states.py
│   │   └── notes_states.py
│   ├── scheduler/                # Background jobs
│   │   ├── setup.py
│   │   └── jobs.py
│   └── utils/                    # Helpers & constants
│       ├── text.py               # Bilingual text constants
│       ├── helpers.py
│       ├── validators.py
│       └── file_utils.py
├── 🧪 tests/
│   ├── conftest.py
│   ├── test_handlers/
│   ├── test_repositories/
│   └── test_services/
├── 📝 .env.example
├── 📝 alembic.ini
├── 📦 pyproject.toml
└── 📄 README.md
```

---

## 📦 Installation Guide

### Prerequisites

- Python 3.12+
- PostgreSQL 16+
- Redis 7+
- Docker & Docker Compose (recommended)
- A Telegram Bot Token from [@BotFather](https://t.me/BotFather)
- An OpenRouter API key from [openrouter.ai](https://openrouter.ai/keys) (free tier available)

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/smart-student-bot.git
cd smart-student-bot

# Configure environment
cp .env.example .env
# Edit .env with your tokens

# Start all services
cd docker
docker compose up --build -d
```

### Option 2: Local Development

```bash
# Clone and setup
git clone https://github.com/yourusername/smart-student-bot.git
cd smart-student-bot

# Create virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -e ".[dev]"

# Configure environment
cp .env.example .env
# Edit .env with your tokens

# Run migrations
alembic upgrade head

# Start the bot
python -m bot.main
```

---

## ⚙️ Configuration (.env)

| Variable | Description | Default |
|----------|-------------|---------|
| `BOT_TOKEN` | Telegram bot token from @BotFather | — |
| `POSTGRES_USER` | PostgreSQL username | `student_bot` |
| `POSTGRES_PASSWORD` | PostgreSQL password | `secure_password_here` |
| `POSTGRES_DB` | PostgreSQL database name | `student_bot_db` |
| `POSTGRES_HOST` | PostgreSQL host | `localhost` |
| `POSTGRES_PORT` | PostgreSQL port | `5432` |
| `REDIS_HOST` | Redis host | `localhost` |
| `REDIS_PORT` | Redis port | `6379` |
| `AI_API_KEY` | OpenRouter API key | — |
| `AI_BASE_URL` | AI provider base URL | `https://openrouter.ai/api/v1` |
| `AI_MODEL` | AI model identifier | `meta-llama/llama-3-8b-instruct:free` |
| `ADMIN_IDS_STR` | Comma-separated admin Telegram IDs | — |
| `TIMEZONE` | Bot timezone | `Asia/Tehran` |
| `REMINDER_MINUTES_BEFORE_CLASS` | Minutes before class to remind | `15` |
| `DAILY_SUMMARY_HOUR` | Hour to send daily summary (24h) | `6` |
| `DAILY_SUMMARY_MINUTE` | Minute to send daily summary | `0` |
| `UPLOAD_DIR` | File upload directory | `./uploads` |
| `MAX_FILE_SIZE_MB` | Max PDF upload size (MB) | `20` |
| `RATE_LIMIT_MESSAGES` | Max messages per period | `20` |
| `RATE_LIMIT_PERIOD` | Rate limit window (seconds) | `60` |

---

## 🗄️ Database Setup

The bot uses **PostgreSQL** with **SQLAlchemy 2.0 async** and **Alembic** for migrations.

### Models

| Model | Description |
|-------|-------------|
| `User` | Telegram user profile (name, university, major, semester) |
| `Course` | Course info (name, professor, room) |
| `ClassSchedule` | Weekly class timetable |
| `Assignment` | Assignments with deadlines |
| `Exam` | Exams with dates and locations |
| `StudySession` | Study time tracking per course |
| `PDFDocument` | Uploaded PDF notes |
| `Flashcard` | AI-generated flashcards |
| `Quiz` | AI-generated quizzes |
| `Notification` | Notification preferences |

### Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

---

## 🏃 Running the Application

### Docker

```bash
cd docker
docker compose up --build -d

# View logs
docker compose logs -f bot

# Stop
docker compose down
```

### Local

```bash
python -m bot.main
```

The bot will:
1. Create all database tables automatically
2. Start the APScheduler with 4 background jobs
3. Begin polling Telegram for updates

---

## 🐳 Docker Setup

The `docker-compose.yml` runs 3 services:

| Service | Image | Port | Purpose |
|---------|-------|------|---------|
| `db` | `postgres:16-alpine` | `5432` | Database |
| `redis` | `redis:7-alpine` | `6379` | Cache & queue |
| `bot` | Custom build | — | Bot application |

```bash
# Full rebuild
docker compose down --volumes
docker compose up --build -d

# Check status
docker compose ps

# View bot logs
docker compose logs bot --tail 50
```

---

## 💡 Usage Examples

### Adding a Course
1. Tap **📚 دروس من / My Courses** (or use the menu)
2. Select **افزودن درس / Add Course**
3. Enter course name, professor, and room

### Uploading Notes
1. Tap **📁 جزوات من / My Notes**
2. Send a PDF file
3. Select the course for the note

### AI Chat
1. Tap **🤖 هوش مصنوعی / AI Features**
2. Select **💬 چت با هوش مصنوعی / Chat with AI**
3. Type any question — get an AI response
4. Send **لغو** to exit

### Study Timer
1. Tap **⏱️ شروع مطالعه / Start Studying**
2. Select the course you're studying
3. Study...
4. Tap **پایان مطالعه / Stop Studying**
5. View your study report

---

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=bot

# Run specific test
pytest tests/test_handlers/test_start.py
```

---

## 🚢 Deployment

### Production Checklist

- [ ] Set a strong `POSTGRES_PASSWORD`
- [ ] Set your real `BOT_TOKEN`
- [ ] Set `ADMIN_IDS_STR` to your Telegram user ID
- [ ] Configure `AI_API_KEY` with a valid key
- [ ] Set `REMINDER_MINUTES_BEFORE_CLASS` as needed
- [ ] Configure `DAILY_SUMMARY_HOUR` and `DAILY_SUMMARY_MINUTE`
- [ ] Use `docker compose up -d` for production

### Environment Variables for Production

```env
POSTGRES_PASSWORD=your_strong_password_here
ADMIN_IDS_STR=your_telegram_id
TIMEZONE=Asia/Tehran
```

---

## 🗺️ Roadmap

- [ ] Multi-language support beyond Persian/English
- [ ] Calendar integration (Google Calendar sync)
- [ ] File sharing between students
- [ ] Group study sessions
- [ ] GPA calculator
- [ ] Voice message support
- [ ] Web dashboard for analytics
- [ ] Mobile app (Flutter/React Native)

---

## 🔮 Future Improvements

- [ ] Implement conversation memory for AI chat (multi-turn context)
- [ ] Add support for multiple AI providers (switchable)
- [ ] Add push notifications via Firebase
- [ ] Implement WebSocket for real-time updates
- [ ] Add LMS integration (Moodle, Canvas)
- [ ] Add plagiarism detection for notes
- [ ] Implement spaced repetition for flashcards
- [ ] Add collaborative note-taking

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run linter
ruff check bot/

# Run tests
pytest
```

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- [aiogram](https://aiogram.dev) — Async Telegram bot framework
- [SQLAlchemy](https://sqlalchemy.org) — Python SQL toolkit
- [PostgreSQL](https://postgresql.org) — Advanced open-source database
- [OpenRouter](https://openrouter.ai) — Free AI model access
- [Docker](https://docker.com) — Container platform
- [Pydantic](https://docs.pydantic.dev) — Data validation

---

<div dir="rtl">

# 🎓 ربات دستیار هوشمند دانشجو

### ربات تلگرام دوزبانه برای دانشجویان

**فارسی / [English](#-smart-student-bot)**

ربات تلگرامی جامع برای مدیریت زندگی دانشگاهی — برنامه هفتگی، تکالیف، امتحانات، پیگیری مطالعه، جزوات و امکانات هوش مصنوعی.

---

## 📖 توضیحات

ربات دستیار هوشمند دانشجو یک ابزار جامع برای دانشجویان است که ابزارهای متنوعی برای سازماندهی دروس، پیگیری برنامه، مدیریت تکالیف و امتحانات، نظارت بر زمان مطالعه، ذخیره جزوات و استفاده از هوش مصنوعی برای خلاصه‌سازی و پرسش و پاسخ ارائه می‌دهد — همه از داخل تلگرام.

**رابط دوزبانه** — هر پیام، دکمه و راهنما به صورت **فارسی و انگلیسی** نمایش داده می‌شود.

---

## ✨ امکانات

| امکان | توضیح |
|-------|-------|
| 📋 **برنامه امروز** | مشاهده کلاس‌های امروز با ساعت، استاد و اتاق |
| 📅 **برنامه هفتگی** | مشاهده برنامه کامل هفته |
| 📚 **مدیریت دروس** | افزودن، ویرایش و حذف دروس |
| 📝 **تکالیف** | پیگیری تکالیف با مهلت و وضعیت تکمیل |
| 🎓 **امتحانات** | ثبت امتحانات با تاریخ، محل و شمارش معکوس |
| ⏱️ **تایمر مطالعه** | شروع/پایان جلسه مطالعه با پیگیری به تفکیک درس |
| 📊 **گزارش مطالعه** | گزارش روزانه و هفتگی زمان مطالعه |
| 📁 **جزوات (PDF)** | آپلود، سازماندهی و جستجوی جزوات PDF |
| 🤖 **چت هوش مصنوعی** | گفتگوی آزاد با هوش مصنوعی (Llama 3) |
| 📋 **خلاصه‌سازی AI** | خلاصه خودکار جزوات آپلود شده |
| 🃏 **فلش کارت AI** | ساخت فلش کارت از جزوات برای مرور |
| 📝 **آزمون AI** | ساخت سوالات چهارگزینه‌ای از مطالب درسی |
| ❓ **پرسش AI** | پرسش سوال درباره جزوات آپلود شده |
| 🔔 **یادآوری هوشمند** | یادآوری خودکار کلاس‌ها، امتحانات و تکالیف |
| 🌅 **خلاصه روزانه** | نمای کلی برنامه صبحگاهی به صورت خودکار |
| ⚙️ **تنظیمات** | مدیریت پروفایل و ترجیحات اعلان |
| 🛡️ **ضد اسپم** | محدودیت نرخ پیام برای جلوگیری از سوءاستفاده |
| 👨‍💼 **پنل مدیریت** | ارسال پیام همگانی و مشاهده آمار کاربران |

---

## 🚀 دمو

ربات را مستقیماً در تلگرام امتحان کنید: **[@atudentsahand_bot](https://t.me/atudentsahand_bot)**

1. برای شروع `/start` بزنید
2. ثبت نام دوزبانه را تکمیل کنید (نام، دانشگاه، رشته، ترم)
3. دکمه‌های منو را کاوش کنید
4. **🤖 هوش مصنوعی** → **💬 چت با هوش مصنوعی** برای گفتگوی آزاد

---

## 🛠️ فناوری‌ها

| لایه | فناوری |
|------|--------|
| **زبان** | پایتون 3.12+ |
| **فریم‌ورک ربات** | aiogram 3.x |
| **پایگاه داده** | PostgreSQL 16 (async) |
| **ORM** | SQLAlchemy 2.0 |
| **مایگریشن** | Alembic |
| **کش/صف** | Redis 7 |
| **برنامه‌ریز** | APScheduler 3.x |
| **ارائه‌دهنده AI** | OpenRouter (Llama 3 8B — رایگان) |
| **پردازش PDF** | PyPDF2 |
| **کانتینرسازی** | Docker + Docker Compose |

---

## 📦 راهنمای نصب

### پیش‌نیازها

- پایتون 3.12+
- PostgreSQL 16+
- Redis 7+
- Docker و Docker Compose (توصیه شده)
- توکن ربات تلگرام از [@BotFather](https://t.me/BotFather)
- کلید API از [openrouter.ai](https://openrouter.ai/keys) (رایگان)

### گزینه ۱: Docker (توصیه شده)

```bash
git clone https://github.com/yourusername/smart-student-bot.git
cd smart-student-bot
cp .env.example .env
# فایل .env را ویرایش کنید
cd docker
docker compose up --build -d
```

### گزینه ۲: توسعه محلی

```bash
git clone https://github.com/yourusername/smart-student-bot.git
cd smart-student-bot
python -m venv .venv
.venv\Scripts\activate       # ویندوز
source .venv/bin/activate    # لینوکس
pip install -e ".[dev]"
cp .env.example .env
# فایل .env را ویرایش کنید
alembic upgrade head
python -m bot.main
```

---

## ⚙️ متغیرهای محیطی (.env)

| متغیر | توضیحات | پیش‌فرض |
|--------|---------|---------|
| `BOT_TOKEN` | توکن ربات تلگرام | — |
| `POSTGRES_USER` | نام کاربری PostgreSQL | `student_bot` |
| `POSTGRES_PASSWORD` | رمز عبور PostgreSQL | `secure_password_here` |
| `POSTGRES_DB` | نام پایگاه داده | `student_bot_db` |
| `POSTGRES_HOST` | هاست PostgreSQL | `localhost` |
| `POSTGRES_PORT` | پورت PostgreSQL | `5432` |
| `REDIS_HOST` | هاست Redis | `localhost` |
| `REDIS_PORT` | پورت Redis | `6379` |
| `AI_API_KEY` | کلید API OpenRouter | — |
| `AI_BASE_URL` | آدرس ارائه‌دهنده AI | `https://openrouter.ai/api/v1` |
| `AI_MODEL` | مدل هوش مصنوعی | `meta-llama/llama-3-8b-instruct:free` |
| `ADMIN_IDS_STR` | شناسه‌های تلگرام ادمین | — |
| `TIMEZONE` | منطقه زمانی ربات | `Asia/Tehran` |

---

## 🏗️ نمای کلی معماری

```mermaid
graph TB
    User["👤 کاربر تلگرام"] --> Bot["🤖 ربات aiogram"]
    Bot --> MW["🔧 میان‌افزارها"]
    MW --> Log["📝 لاگینگ"]
    MW --> DB["🗄️ نشست پایگاه داده"]
    MW --> Spam["🛡️ ضد اسپم"]
    MW --> Auth["🔐 بررسی ثبت نام"]
    Auth --> Router["📡 روترها"]
    Router --> Start["/start و منو"]
    Router --> Schedule["📅 برنامه"]
    Router --> Assignment["📝 تکالیف"]
    Router --> Exam["🎓 امتحانات"]
    Router --> Study["⏱️ تایمر مطالعه"]
    Router --> Notes["📁 جزوات"]
    Router --> AI["🤖 هوش مصنوعی"]
    Start --> Service["⚙️ لایه سرویس"]
    Service --> Repo["📦 مخزن‌ها"]
    Repo --> DBEngine["🐘 PostgreSQL"]
    AI --> OpenRouter["🌐 OpenRouter"]
```

---

## 🗺️ نقشه راه

- [ ] پشتیبانی از زبان‌های بیشتر
- [ ] ادغام تقویم (همگام‌سازی با Google Calendar)
- [ ] اشتراک‌گذاری فایل بین دانشجویان
- [ ] جلسات مطالعه گروهی
- [ ] ماشین‌حساب GPA
- [ ] پشتیبانی از پیام صوتی
- [ ] داشبورد وب برای تحلیل‌ها
- [ ] اپلیکیشن موبایل

---

## 🔮 بهبودهای آینده

- [ ] پیاده‌سازی حافظه مکالمه برای چت AI
- [ ] اضافه کردن پشتیبانی از ارائه‌دهندگان AI متعدد
- [ ] اضافه کردن اعلان‌های Push از طریق Firebase
- [ ] ادغام با سامانه‌های آموزشی (Moodle, Canvas)
- [ ] پیاده‌سازی تکرار فاصله‌دار برای فلش کارت‌ها

---

## 🤝 مشارکت

مشارکت شما خوشامد است!

1. مخزن را Fork کنید
2. شاخه ویژگی بسازید (`git checkout -b feature/ویژگی-جدید`)
3. تغییرات را commit کنید
4. به شاخه push کنید
5. Pull Request باز کنید

---

## 📄 مجوز

این پروژه تحت مجوز MIT است — جزئیات در فایل [LICENSE](LICENSE).

---

## 🙏 قدردانی

- [aiogram](https://aiogram.dev) — فریم‌ورک ربات تلگرام
- [SQLAlchemy](https://sqlalchemy.org) — ابزار SQL پایتون
- [PostgreSQL](https://postgresql.org) — پایگاه داده متن‌باز
- [OpenRouter](https://openrouter.ai) — دسترسی رایگان به مدل‌های AI
- [Docker](https://docker.com) — پلتفرم کانتینر

</div>

---

<div align="center">

**Made with ❤️ for university students**

</div>
