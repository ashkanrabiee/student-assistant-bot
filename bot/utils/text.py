"""Bilingual text constants (Persian + English)."""

from datetime import datetime


# ── General ──────────────────────────────────────────────
WELCOME = "سلام {name}! 🎓\nبه ربات دستیار هوشمند دانشجو خوش آمدید!\n\nHi {name}! Welcome to Smart Student Bot!"
WELCOME_BACK = "خوش آمدید مجدد، {name}! 👋\nWelcome back, {name}!"
GOODBYE = "خداحافظ! موفق باشید!\nGoodbye! Good luck!"
ERROR = "خطایی رخ داد.\nAn error occurred."
NOT_FOUND = "موردی یافت نشد.\nNot found."
CONFIRM = "آیا مطمئن هستید؟\nAre you sure?"
YES = "بله ✅"
NO = "خیر ❌"
CANCEL = "لغو ✖"
BACK = "بازگشت 🔙"
SAVE = "ذخیره 💾"
EDIT = "ویرایش ✏️"
DELETE = "حذف 🗑️"
DONE = "انجام شد ✅"
SUCCESS = "عملیات با موفقیت انجام شد.\nDone successfully!"

# ── Registration ──────────────────────────────────────────
REGISTRATION_START = "لطفاً اطلاعات خود را وارد کنید.\nPlease enter your information."
ASK_NAME = "نام و نام خانوادگی خود را وارد کنید:\nEnter your full name:"
ASK_UNIVERSITY = "نام دانشگاه خود را وارد کنید:\nEnter your university:"
ASK_MAJOR = "رشته تحصیلی خود را وارد کنید:\nEnter your major:"
ASK_SEMESTER = "ترم فعلی خود را وارد کنید (عدد):\nEnter your current semester (number):"
REGISTRATION_COMPLETE = "ثبت نام با موفقیت انجام شد! ✅\nRegistration complete! You can now use the bot."

# ── Main Menu ─────────────────────────────────────────────
MAIN_MENU = "منوی اصلی 🏠\nMain Menu"
BTN_TODAY_SCHEDULE = "برنامه امروز 📋"
BTN_WEEKLY_SCHEDULE = "برنامه هفتگی 📅"
BTN_MY_COURSES = "دروس من 📚"
BTN_MY_ASSIGNMENTS = "تکالیف من 📝"
BTN_MY_EXAMS = "امتحانات من 🎓"
BTN_START_STUDY = "شروع مطالعه ⏱️"
BTN_STOP_STUDY = "پایان مطالعه ⏹️"
BTN_STUDY_REPORT = "گزارش مطالعه 📊"
BTN_MY_NOTES = "جزوات من 📁"
BTN_AI_FEATURES = "هوش مصنوعی 🤖"
BTN_SETTINGS = "تنظیمات ⚙️"
BTN_HELP = "راهنما ❓"

# ── Course Management ─────────────────────────────────────
COURSE_ADD = "افزودن درس ➕\nAdd Course"
COURSE_EDIT = "ویرایش درس ✏️\nEdit Course"
COURSE_DELETE = "حذف درس 🗑️\nDelete Course"
COURSE_LIST = "دروس من 📚\nMy Courses"
COURSE_EMPTY = "هنوز درسی اضافه نکرده‌اید.\nNo courses added yet."
ASK_COURSE_NAME = "نام درس را وارد کنید:\nEnter course name:"
ASK_PROFESSOR = "نام استاد را وارد کنید:\nEnter professor name:"
ASK_ROOM = "شماره اتاق/کلاس را وارد کنید:\nEnter room/class number:"
COURSE_ADDED = "درس «{name}» اضافه شد. ✅\nCourse '{name}' added!"
COURSE_UPDATED = "درس «{name}» ویرایش شد. ✅\nCourse '{name}' updated!"
COURSE_DELETED = "درس «{name}» حذف شد. 🗑️\nCourse '{name}' deleted!"
SELECT_COURSE = "یک درس انتخاب کنید:\nSelect a course:"
NO_COURSE = "ابتدا یک درس اضافه کنید.\nAdd a course first."

# ── Schedule ──────────────────────────────────────────────
SCHEDULE_TODAY = "برنامه روز {day}"
SCHEDULE_WEEKLY = "برنامه هفتگی 📅\nWeekly Schedule"
SCHEDULE_EMPTY = "برنامه‌ای ثبت نشده.\nNo schedule found."
SCHEDULE_ITEM = "🔸 {course} | {professor} | 🏫 {room}\n   ⏰ {start} - {end}"
ASK_DAY = "روز هفته را انتخاب کنید:\nSelect day:"
ASK_START_TIME = "ساعت شروع را وارد کنید (مثال: 08:30):\nEnter start time (e.g. 08:30):"
ASK_END_TIME = "ساعت پایان را وارد کنید (مثال: 10:00):\nEnter end time (e.g. 10:00):"
SCHEDULE_CLASS_ADDED = "کلاس {course} روز {day} ساعت {start}-{end} اضافه شد. ✅\nClass {course} added for {day} {start}-{end}!"
SCHEDULE_CLASS_DELETED = "کلاس حذف شد. 🗑️\nClass deleted!"
REMINDER_CLASS = "⏰ یادآوری: کلاس {course} در {minutes} دقیقه!\n.Reminder: {course} starts in {minutes} min!\n🏫 Room: {room}"

# ── Day Names ─────────────────────────────────────────────
DAYS = {
    0: "شنبه / Sat",
    1: "یکشنبه / Sun",
    2: "دوشنبه / Mon",
    3: "سه‌شنبه / Tue",
    4: "چهارشنبه / Wed",
    5: "پنجشنبه / Thu",
    6: "جمعه / Fri",
}

# ── Assignment Management ─────────────────────────────────
ASSIGNMENT_ADD = "افزودن تکلیف ➕\nAdd Assignment"
ASSIGNMENT_EDIT = "ویرایش تکلیف ✏️\nEdit Assignment"
ASSIGNMENT_DELETE = "حذف تکلیف 🗑️\nDelete Assignment"
ASSIGNMENT_LIST = "تکالیف من 📝\nMy Assignments"
ASSIGNMENT_EMPTY = "تکلیفی ثبت نشده.\nNo assignments yet."
ASSIGNMENT_COMPLETED = "تکلیف «{title}» تکمیل شد! ✅\nAssignment '{title}' completed!"
ASK_ASSIGNMENT_TITLE = "عنوان تکلیف را وارد کنید:\nEnter assignment title:"
ASK_ASSIGNMENT_DESCRIPTION = "توضیحات تکلیف (اختیاری):\nDescription (optional):"
ASK_DEADLINE = "مهلت تحویل (مثال: 1403/06/15 23:59):\nDeadline (e.g. 2024/09/05 23:59):"
ASSIGNMENT_ADDED = "تکلیف «{title}» اضافه شد. ✅\nAssignment '{title}' added!"
ASSIGNMENT_OVERDIDE = "⏰ مهلت تمام شده!\nDeadline passed!\n📝 {title} - 📚 {course}"
REMINDER_ASSIGNMENT = "⏰ یادآوری: مهلت «{title}» تا {hours} ساعت دیگر!\nReminder: '{title}' due in {hours} hours!\n📚 {course}"

# ── Exam Management ───────────────────────────────────────
EXAM_ADD = "افزودن امتحان ➕\nAdd Exam"
EXAM_EDIT = "ویرایش امتحان ✏️\nEdit Exam"
EXAM_DELETE = "حذف امتحان 🗑️\nDelete Exam"
EXAM_LIST = "امتحانات من 🎓\nMy Exams"
EXAM_EMPTY = "امتحانی ثبت نشده.\nNo exams scheduled."
ASK_EXAM_TITLE = "عنوان امتحان را وارد کنید:\nEnter exam title:"
ASK_EXAM_DATE = "تاریخ امتحان (مثال: 1403/06/20 10:00):\nExam date (e.g. 2024/09/10 10:00):"
ASK_EXAM_LOCATION = "محل امتحان (اختیاری):\nLocation (optional):"
ASK_EXAM_NOTES = "توضیحات امتحان (اختیاری):\nNotes (optional):"
EXAM_ADDED = "امتحان «{title}» اضافه شد. ✅\nExam '{title}' added!"
EXAM_COUNTDOWN = "🎓 {title}\n📚 {course}\n📅 {date}\n⏰ {remaining}"
REMINDER_EXAM = "⏰ یادآوری: امتحان «{title}» فردا!\nReminder: Exam '{title}' tomorrow!\n📍 {location}"

# ── Study Tracker ─────────────────────────────────────────
STUDY_STARTED = "⏱️ مطالعه شروع شد!\nStudy started!\n📚 {course}\n⏰ {time}"
STUDY_STOPPED = "✅ مطالعه تمام شد!\nStudy finished!\n⏱️ {duration} دقیقه / minutes"
STUDY_NO_ACTIVE = "مطالعه‌ای فعال نیست.\nNo active study session."
STUDY_REPORT_DAILY = "📊 گزارش روزانه\nDaily Report\n📅 {date}\n⏱️ {total} دقیقه / min"
STUDY_REPORT_WEEKLY = "📊 گزارش هفتگی\nWeekly Report\n📅 {start} - {end}\n⏱️ {total} دقیقه / min"
STUDY_COURSE_BREAKDOWN = "by course:"
STUDY_NOTHING = "امروز مطالعه‌ای ثبت نشده.\nNo study logged today."

# ── Notes & PDF ───────────────────────────────────────────
PDF_UPLOAD = "فایل PDF را ارسال کنید:\nSend a PDF file:"
PDF_UPLOADED = "فایل «{name}» آپلود شد. ✅\nFile '{name}' uploaded!"
PDF_TOO_LARGE = "حجم فایل بیشتر از {max_mb} مگابایت است.\nFile exceeds {max_mb}MB limit."
PDF_NOT_VALID = "فایل معتبر نیست. PDF بفرستید.\nInvalid file. Send a PDF."
PDF_LIST = "جزوات شما 📁\nYour Notes:"
PDF_EMPTY = "جزوه‌ای آپلود نشده.\nNo notes uploaded."
PDF_SELECT_COURSE = "درس این جزوه را انتخاب کنید:\nSelect course for this note:"
PDF_SEARCH = "جستجوی جزوه 🔍\nSearch Notes:"
PDF_SEARCH_EMPTY = "نتیجه‌ای یافت نشد.\nNo results found."
PDF_DELETED = "جزوه «{name}» حذف شد. 🗑️\nNote '{name}' deleted!"

# ── AI Features ───────────────────────────────────────────
AI_NOT_AVAILABLE = "هوش مصنوعی فعال نیست.\nAI is not configured.\n⚙️ کلید API را تنظیم کنید / Set your API key."
AI_MENU = "🤖 هوش مصنوعی 🇮🇷🇬🇧\nAI Features\n\nPowered by DeepSeek"
AI_SUMMARIZE = "خلاصه جزوه 📋"
AI_FLASHCARD = "فلش کارت 🃏"
AI_QUIZ = "آزمون 📝"
AI_ASK = "پرسش از جزوه 💬"
AI_CHAT = "چت با هوش مصنوعی 🤖"
AI_CHAT_PROMPT = "پیام خود را بفرستید.\nSend your message.\nلغو برای خروج / Send 'لغو' to exit."
AI_SUMMARIZING = "در حال خلاصه‌سازی...\nSummarizing..."
AI_SUMMARY_READY = "📋 خلاصه:\n\n{summary}"
AI_FLASHCARD_CREATED = "فلش کارت‌ها ساخته شد! 🃏\nFlashcards created!"
AI_QUIZ_CREATED = "آزمون آماده! {count} سوال\nQuiz ready! {count} questions"
AI_QUIZ_QUESTION = "❓ سوال {current}/{total}\n\n{question}"
AI_QUIZ_RESULT = "📊 نتیجه: {correct}/{total} ({percent}%)\nResult: {correct}/{total} ({percent}%)"
AI_ASK_PROMPT = "سوال خود را بپرسید:\nAsk your question about the notes:"
AI_ASK_ANSWER = "💬 پاسخ:\n\n{answer}"

# ── Notifications ─────────────────────────────────────────
NOTIFICATIONS_ON = "یادآوری‌ها فعال شدند. 🔔\nNotifications enabled!"
NOTIFICATIONS_OFF = "یادآوری‌ها غیرفعال شد 🔕\nNotifications disabled!"
DAILY_SUMMARY = "🌅 خلاصه امروز:\nToday's Schedule:\n\n{schedule}"
DAILY_SUMMARY_EMPTY = "🌅 روز بی‌برنامه! استراحت کنید.\nFree day! Relax!"

# ── Settings ──────────────────────────────────────────────
SETTINGS = "⚙️ تنظیمات\nSettings"
SETTINGS_PROFILE = "پروفایل من 👤"
SETTINGS_NOTIFICATIONS = "یادآوری‌ها 🔔"
SETTINGS_LANGUAGE = "زبان / Language 🌐"
PROFILE_INFO = "👤 پروفایل:\n\nنام / Name: {name}\nدانشگاه / Uni: {university}\nرشته / Major: {major}\nترم / Semester: {semester}"

# ── Admin ─────────────────────────────────────────────────
ADMIN_PANEL = "🔧 پنل مدیریت\nAdmin Panel"
ADMIN_STATS = "📊 آمار\nStats"
ADMIN_BROADCAST = "📨 ارسال همگانی\nBroadcast"
ADMIN_USER_LIST = "👥 کاربران\nUsers"
ADMIN_TOTAL_USERS = "تعداد کاربران: {count}\nTotal users: {count}"
ADMIN_BROADCAST_PROMPT = "پیام را بفرستید:\nEnter broadcast message:"
ADMIN_BROADCAST_SENT = "ارسال شد به {count} کاربر! ✅\nSent to {count} users!"
ADMIN_UNAUTHORIZED = "دسترسی ندارید.\nAccess denied."

# ── Help ──────────────────────────────────────────────────
HELP_TEXT = """❓ راهنما / Help

📋 برنامه امروز / Today's Schedule
📅 برنامه هفتگی / Weekly Schedule
📚 دروس من / My Courses
📝 تکالیف من / My Assignments
🎓 امتحانات من / My Exams
⏱️ شروع مطالعه / Start Studying
📊 گزارش مطالعه / Study Report
📁 جزوات من / My Notes
🤖 هوش مصنوعی / AI Features
⚙️ تنظیمات / Settings

از دکمه‌های زیر استفاده کنید.\nUse the buttons below."""

# ── Callback Data Prefixes ────────────────────────────────
CB_MENU_TODAY = "menu:today"
CB_MENU_WEEKLY = "menu:weekly"
CB_MENU_COURSES = "menu:courses"
CB_MENU_ASSIGNMENTS = "menu:assignments"
CB_MENU_EXAMS = "menu:exams"
CB_MENU_STUDY = "menu:study"
CB_MENU_REPORT = "menu:report"
CB_MENU_NOTES = "menu:notes"
CB_MENU_AI = "menu:ai"
CB_MENU_SETTINGS = "menu:settings"
CB_MENU_HELP = "menu:help"
CB_COURSE_SELECT = "course_select:"
CB_COURSE_DELETE = "course_delete:"
CB_CLASS_ADD = "class_add:"
CB_CLASS_DELETE = "class_delete:"
CB_ASSIGNMENT_COMPLETE = "assignment_complete:"
CB_ASSIGNMENT_DELETE = "assignment_delete:"
CB_EXAM_DELETE = "exam_delete:"
CB_PDF_COURSE = "pdf_course:"
CB_PDF_DELETE = "pdf_delete:"
CB_STUDY_COURSE = "study_course:"
CB_AI_COURSE = "ai_course:"
CB_QUIZ_ANSWER = "quiz_answer:"
CB_FLASHCARD_SHOW = "flashcard_show:"
CB_BACK_MENU = "back_menu"


def format_time_persian(dt: datetime) -> str:
    return dt.strftime("%H:%M")


def format_date_persian(dt: datetime) -> str:
    return dt.strftime("%Y/%m/%d %H:%M")


def countdown_text(target: datetime) -> str:
    now = datetime.now()
    diff = target - now
    days = diff.days
    hours, remainder = divmod(diff.seconds, 3600)
    minutes = remainder // 60
    parts = []
    if days > 0:
        parts.append(f"{days}d / {days} روز")
    if hours > 0:
        parts.append(f"{hours}h / {hours} ساعت")
    if minutes > 0:
        parts.append(f"{minutes}m / {minutes} دقیقه")
    return " ⏰ ".join(parts) if parts else "Now / الان"
