#!/usr/bin/env python3
"""Builds index.html for Novi 2.0. Every word on the page is written here, in English and
繁體中文 side by side; the attribute on <html> shows one of them (site.js).

The page is one long scroll: the phone rises, the camera dives into its screen, you watch
Novi plan a week on its own, then the camera pulls back out. Plans and prices follow the
2.0 app (Pro.swift's PlanTable, CloudBrain.freeDaily / proDaily). Only what the app does
goes on the page; no numbers without a source."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STORE_URL = "https://apps.apple.com/app/id6829156001"
EMAIL = "jerrytai8888@gmail.com"
# 2.0 (戴董 12/7): everyone gets the AI secretary free; Novi Pro buys more AI use, not another tier.
# Daily AI answers match the server (novi-api FREE_DAILY 30, PRO_DAILY 200). Pro is told as about PRO_TIMES× the free plan's
# AI usage and a more powerful model, never as a count (戴董 12/11; the app's CloudBrain.proTimes rounds the same way).
# Still open, so not on the page: Novi Plus, the early-bird gift, any trial.
FREE_DAILY, PRO_DAILY = 30, 200
PRO_TIMES = max(1, round(PRO_DAILY / FREE_DAILY))
PRO_MONTH, PRO_YEAR = "US$4.99", "US$29.99"   # US App Store, checked 12/7

# Kept in step with META in site.js.
TITLE_EN = "Novi: AI Planner. Your everyday AI agent."
TITLE_ZH = "Novi：你的日常 AI 秘書"
DESC_EN = ("Novi is an AI agent on your iPhone that knows your week. It plans ahead, reminds you "
           "before you forget, and handles life's small stuff. You just say yes.")
DESC_ZH = "Novi 是 iPhone 上懂你一週的 AI 秘書。它先排好、在你忘記前提醒你，生活大小事都幫你處理。你只要說好。"


def both(zh, en, tag="span", cls="", attrs=""):
    c = ' class="%s"' % cls if cls else ""
    a = " " + attrs if attrs else ""
    return '<%s%s%s lang="zh-Hant">%s</%s><%s%s%s lang="en">%s</%s>' % (tag, c, a, zh, tag, tag, c, a, en, tag)


def icon(name):
    return '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><use href="#%s"/></svg>' % name


def tick(zh, en):
    return '%s%s' % (icon("i-check"), both(zh, en))


HEAD = "assets/novi3d/head.webp"
OK = lambda zh, en: '<em class="ok">%s</em>' % tick(zh, en)

# Apple's own badge, unchanged (App Store Marketing Guidelines): black, at least 40 px tall,
# a quarter of its height clear around it. The page's language picks the badge's language.
store = ('<a class="store" data-store href="%s">'
         '<img lang="en" src="assets/badges/app-store-en.svg" width="120" height="40" alt="Download on the App Store">'
         '<img lang="zh-Hant" src="assets/badges/app-store-zh-tw.svg" width="109" height="40" alt="在 App Store 下載"></a>') % STORE_URL
search = both("或在 App Store 搜尋「Novi AI Planner」", "Or search &ldquo;Novi AI Planner&rdquo;", "p", "search")

# ---------- first screen: life's small stuff floats around the phone ----------
# (object, 中文, English, x, y, depth, x/y on a phone or None to hide there)
CHIPS = [
    ("tooth", "週四 3 點看牙醫", "Dentist Thu 3 PM", 12, 31, .95, (16, 63)),
    ("key", "1 號繳房租", "Rent on the 1st", 22, 58, .55, (80, 57)),
    ("gift", "週日媽媽生日", "Mom's birthday Sun", 8, 80, .8, (17, 80)),
    ("coffee", "咖啡 150", "Coffee $5.50", 29, 88, .42, (30, 95)),
    ("books", "週三生物期中考", "Bio midterm Wed", 88, 29, .75, None),
    ("dumbbell", "下班去健身", "Gym after work", 79, 55, .45, None),
    ("passport", "週五搭飛機", "Flight Friday", 93, 74, 1, None),
    ("milk", "買牛奶", "Buy milk", 85, 91, .5, None),
]
chips = "\n".join(
    '        <span class="chip" style="--x:%s;--y:%s;--z:%s"%s><img src="assets/obj/%s.webp" width="320" height="320" alt=""><b>%s</b></span>'
    % (x, y, z, ' data-m="%d,%d"' % m if m else "", o, both(zh, en)) for o, zh, en, x, y, z, m in CHIPS)

# ---------- inside the phone ----------
WEEK = [
    ("一", "Mon", [("", "上班 9–17", "Work 9–5"), ("new d0", "複習 19:00", "Review 7 PM")]),
    ("二", "Tue", [("", "上班 9–17", "Work 9–5"), ("new d1", "複習 19:30", "Review 7:30 PM")]),
    ("三", "Wed", [("exam", "生物期中考 10:00", "Bio midterm 10 AM"), ("", "上班 13–17", "Work 1–5")]),
    ("四", "Thu", [("", "上班 9–14", "Work 9–2"), ("mine", "看牙醫 15:00", "Dentist 3 PM"),
                   ("moved d2", "<s>團隊會議 15:00</s> 16:30", "<s>Team sync 3 PM</s> 4:30 PM")]),
    ("五", "Fri", [("", "上班 9–17", "Work 9–5"), ("hw", "論文截止", "Essay due")]),
    ("六", "Sat", [("", "健身 10:00", "Gym 10 AM")]),
    ("日", "Sun", [("mine", "媽媽生日", "Mom's birthday")]),
]
week = "\n".join(
    '              <li><b>%s</b><span>%s</span></li>' % (both(dz, de), "".join(
        '<em%s>%s</em>' % (' class="%s"' % c if c else "", both(z, e)) for c, z, e in items)) for dz, de, items in WEEK)

LOG = [
    ("07:30", "7:30 AM", "傳了晨間簡報", "Sent your morning brief"),
    ("18:00", "6:00 PM", "提醒你：生物複習", "Reminded you: Bio review"),
    ("21:15", "9:15 PM", "把生物複習改到週二", "Moved Bio review to Tuesday"),
    ("週五 21:00", "Fri 9:00 PM", "問你論文交了沒", "Checked in on your essay"),
    ("週日 20:00", "Sun 8:00 PM", "排好下週", "Planned next week"),
]
log = "\n".join('              <li class="l%d">%s%s</li>' % (i + 1, both(tz, te, "time"), both(z, e))
                for i, (tz, te, z, e) in enumerate(LOG))

BANNERS = [
    ("07:30", "7:30 AM", "晨間簡報：9–17 上班，19:00 複習生物，週三期中考。", "Morning brief: work 9–5, Bio review at 7 PM. Midterm on Wednesday."),
    ("18:00", "6:00 PM", "生物複習再 1 小時開始。", "Bio review starts in 1 hour."),
    ("21:15", "9:15 PM", "生物複習沒做到，改到明天嗎？", "Bio review didn't happen. Move it to tomorrow?"),
    ("週五 21:00", "Fri 9:00 PM", "論文今晚截止，交了嗎？", "Your essay is due tonight. Is it in?"),
    ("週日 20:00", "Sun 8:00 PM", "下週排好了，來看看。", "Next week is planned. Take a look."),
]
banners = "\n".join(
    '              <p class="banner b%d"><img src="%s" width="76" height="76" alt=""><span><b>Novi</b>%s%s</span></p>'
    % (i + 1, HEAD, both(tz, te, "time"), both(z, e, "em")) for i, (tz, te, z, e) in enumerate(BANNERS))


def row(n, tile, ic, bz, be, sz, se, extra=""):
    return ('<div class="row r%d"><span class="tile %s">%s</span><p>%s%s</p>%s</div>'
            % (n, tile, icon(ic), both(bz, be, "b"), both(sz, se), extra))


def act(cls, label, added):
    return '<p class="act %s"><span class="label">%s</span><span class="added">%s</span></p>' % (cls, label, tick(*added))


two = lambda a, b: '<i>%s</i><i class="ghost">%s</i>' % (both(*a), both(*b))
st = lambda cls, zh, en: '<em class="st %s">%s</em>' % (cls, both(zh, en))
stamp = lambda at, zh, en: '              <li class="stamp rev" data-at="%s"><div>%s</div></li>' % (at, both(zh, en))
# Next week at a glance: work stays grey, the four study sessions Novi fitted around it are blue.
WEEK_STRIP = [("一", "M", 1, 1), ("二", "T", 1, 1), ("三", "W", 1, 0), ("四", "T", 1, 1), ("五", "F", 1, 0), ("六", "S", 0, 1), ("日", "S", 0, 0)]
strip = '<p class="wk" aria-hidden="true">%s<em class="k"><b class="w"></b>%s<b class="s"></b>%s</em></p>' % ("".join(
    '<span>%s<b class="%s"></b><b class="%s"></b></span>' % (both(z, e, "i"), "w" if work else "x", "s" if study else "x")
    for z, e, work, study in WEEK_STRIP), both("上班", "Work"), both("讀書", "Study"))
AGENDA = [("9–17", "9–5", "上班", "Work", ""), ("19:00", "7 PM", "複習生物", "Bio review", "exam"), ("週三 10:00", "Wed 10 AM", "生物期中考", "Bio midterm", "exam key")]
agenda = '<ul class="agenda">%s</ul>' % "".join(
    '<li class="%s">%s<i></i>%s</li>' % (cls, both(tz, te, "time"), both(z, e)) for tz, te, z, e, cls in AGENDA)

thread = "\n".join([
    '              <li class="me">%s</li>' % both("咖啡 150", "Coffee $5.50"),
    '              <li class="card done"><div class="row"><span class="tile expense">%s</span><p>%s%s</p>%s</div></li>'
    % (icon("i-expense"), both("150 元", "$5.50", "b"), both("支出 · 餐飲", "Spending · Food"), OK("已記下", "Logged")),
    '              <li class="me rev" data-at="sent"><div>%s</div></li>'
    % both("週四下午三點看牙醫，還有下週三生物期中考", "Dentist Thursday at 3, and my Bio midterm is next Wednesday"),
    '              <li class="dots rev" data-at="think" aria-hidden="true"><div><span></span><span></span><span></span></div></li>',
    '              <li class="novi rev" data-at="reply"><div>%s</div></li>'
    % both("兩件都記好了。看牙醫跟團隊會議撞到，我建議把會議移開。期中考的複習也幫你排好了。",
           "Saved both. The dentist clashes with Team sync, so I'd move that. I also planned review for your midterm."),
    '              <li class="card plan rev" data-at="reply"><div>\n                %s\n                %s\n                %s\n                %s\n                %s\n                %s\n              </div></li>' % (
        '<p class="plan-h">%s%s%s</p>' % (icon("i-spark"), both("Novi 的安排", "Novi&rsquo;s plan", "b"), both("4 項", "4 changes")),
        row(1, "event", "i-event", "週四 15:00", "Thu 3:00 PM", "看牙醫", "Dentist", OK("已存", "Saved")),
        row(2, "todo", "i-move", "週四 16:30", "Thu 4:30 PM", "團隊會議 · 原本 15:00", "Team sync · was 3:00", st("moved", "已移", "Moved")),
        row(3, "exam", "i-exam", "週一 19:00–20:00", "Mon 7:00–8:00 PM", "複習生物期中考", "Review for Bio midterm", st("new", "新增", "New")),
        row(4, "exam", "i-exam", "週二 19:30–20:30", "Tue 7:30–8:30 PM", "複習生物期中考", "Review for Bio midterm", st("new", "新增", "New")),
        act("a1", both("排進行程", "Add to plans"), ("已排進行程", "Added to your plans"))),
    stamp("d1", "週一 07:30", "Monday 7:30 AM"),
    '              <li class="card rev" data-at="d1"><div class="brief"><p class="brief-h"><span class="sunb">%s</span>%s%s</p>%s</div></li>' % (
        icon("i-sun"), both("晨間簡報", "Morning brief", "b"), both("今天 3 件", "3 today", "span", "n"), agenda),
    stamp("d3", "週一 21:15", "Monday 9:15 PM"),
    '              <li class="card rev" data-at="d3"><div>%s%s%s</div></li>' % (
        both("今晚的生物複習沒做到，要改到週二 20:45 嗎？", "Bio review didn't happen tonight. Move it to Tuesday at 8:45 PM?", "p", "say"),
        '<div class="row"><span class="tile exam">%s</span><p>%s%s</p></div>' % (
            icon("i-exam"), both("複習生物", "Bio review", "b"),
            both("<s>週一 19:00</s> → 週二 20:45", "<s>Mon 7:00 PM</s> → Tue 8:45 PM")),
        act("two a3", two(("改時間", "Move it"), ("略過", "Skip")), ("已改到週二 20:45", "Moved to Tue 8:45 PM"))),
    stamp("d4", "週五 21:00", "Friday 9:00 PM"),
    '              <li class="card rev" data-at="d4"><div>%s%s%s</div></li>' % (
        both("論文今晚截止，交了嗎？", "Your essay is due tonight. Is it in?", "p", "say"),
        '<div class="row"><span class="tile homework">%s</span><p>%s%s</p></div>' % (
            icon("i-homework"), both("英文論文", "English essay", "b"), both("今晚 23:59 截止", "Due tonight, 11:59 PM")),
        act("two a4", two(("交了", "Done"), ("還沒", "Not yet")), ("已標為完成", "Marked as done"))),
    stamp("d5", "週日 20:00", "Sunday 8:00 PM"),
    '              <li class="card rev" data-at="d5"><div>%s%s%s</div></li>' % (
        both("下週排好了：在上班時間外排了 4 段讀書。這週 14 件事完成了 12 件。",
             "Next week is planned: 4 study sessions around work. You finished 12 of 14 things this week.", "p", "say"),
        strip,
        act("a5", both("排進行程", "Add to plans"), ("下週排好了", "Next week is set"))),
])

CAPTIONS = [
    ("說就好。", "打字或用說的，一次講好幾件，用你自己的話。", "Just say it.", "Type or talk, a few things at once, in your own words."),
    ("Novi 先排好。", "它看過你的一週，處理撞期，排好複習時間。", "Novi plans ahead.", "It sees your week, fixes a clash, and books review time."),
    ("你說好才算。", "按下排進行程之前，什麼都不會動。", "Nothing changes without you.", "Tap Add to plans. Until then, nothing moves."),
    ("排進你的一週。", "每件事都放進合適的空檔，也設好提醒。", "Planned around your week.", "Every plan lands where it fits, with a reminder."),
    ("不用你開口。", "這是有 Novi 的一週。", "It works before you ask.", "Here is one week with Novi."),
    ("每天的簡報。", "在你選的時間送上晨間簡報。", "Your day, briefed.", "A morning brief at the time you choose."),
    ("準時提醒。", "提醒會像鬧鐘一樣響，不會錯過。", "Reminded in time.", "Reminders ring like an alarm, so they don't slip by."),
    ("沒做到？改好了。", "跳過一段，Novi 會找新的時間。", "Missed it? Moved.", "Skip a session and Novi finds a new time."),
    ("主動確認。", "快到期的事，Novi 會問你完成了沒。", "It checks in.", "When something is due, Novi asks if it's done."),
    ("下週排好了。", "每週日，一次排好下一週。", "Next week, ready.", "Every Sunday, the week ahead planned in one go."),
]
captions = "\n".join('        <li>%s%s</li>' % (both(hz, he, "h2"), both(pz, pe, "p")) for hz, pz, he, pe in CAPTIONS)

# ---------- things you can say: each line can be tried in the box further down ----------
SAY = [
    ("tooth", "週四 3點 看牙醫", "「週四三點看牙醫」", "Dentist Thursday at 3pm", "&ldquo;Dentist Thursday at 3&rdquo;",
     "存成行程，前 1 小時和前 5 分鐘提醒。撞期的話，Novi 會建議怎麼改。",
     "Saved as an event, with reminders 1 hour and 5 minutes before. If it clashes, Novi suggests a fix.", None),
    ("books", "生物期中考 下週三", "「下週三生物期中考」", "Bio midterm next Wed", "&ldquo;Bio midterm next Wednesday&rdquo;",
     "存成考試，前 3 天、前 1 天、前 1 小時提醒。", "Saved as an exam, with reminders 3 days, 1 day and 1 hour before.",
     ("AI 秘書幫你排複習時間", "The AI secretary plans your review time")),
    ("calendar", "論文 週五截止", "「論文週五截止」", "Essay due Friday", "&ldquo;Essay due Friday&rdquo;",
     "存成作業。", "Saved as homework.",
     ("AI 秘書會拆成幾段來排，到期時問你交了沒", "The AI secretary splits it into sessions and checks in when it's due")),
    ("coffee", "咖啡 150", "「咖啡 150」", "Coffee $5.50", "&ldquo;Coffee $5.50&rdquo;",
     "記成支出，分在餐飲。", "Logged as spending, under Food.", None),
    ("key", "薪水入帳 15000", "「薪水入帳 15000」", "Got paid $500", "&ldquo;Got paid $500&rdquo;",
     "記成收入。記帳頁會顯示這個月的收入和還剩多少。", "Saved as income. Spending shows the month's income and what's left.", None),
]


def say_line(o, sz, qz, se, qe, rz, re_, pro):
    arrow = '<span class="try">%s%s</span>'
    btn = '<button class="q" type="button" lang="%s" data-say="%s">%s' + arrow + '</button>'
    small = both(*pro, "small") if pro else ""
    return ('        <li>\n          %s%s\n          <div class="res"><img src="assets/obj/%s.webp" width="320" height="320" alt="" loading="lazy"><p>%s%s</p></div>\n        </li>'
            % (btn % ("zh-Hant", sz, qz, "試試看", icon("i-arrow")), btn % ("en", se, qe, "Try it", icon("i-arrow")),
               o, both(rz, re_), small))


say = "\n".join(say_line(*s) for s in SAY)

# ---------- more than a chat: panels slide past while you scroll down ----------
PANELS = [
    ("p-home", "sun", "首頁從今天開始。", "今天排了什麼、待交什麼，還有這週 Novi 幫你做了什麼。",
     "Home starts with today.", "What's planned, what's due, and what Novi did for you this week.",
     '<div class="mock home"><ul class="counts"><li>%s<b>2 %s</b></li><li>%s<b>3 %s</b></li><li>%s<b>4.5 %s</b></li></ul>'
     '<p class="did">%s<span><b>5</b> %s · <b>1</b> %s</span></p></div>' % (
         both("今天排了", "Today"), both("段", "blocks"), both("待交", "Due"), both("件", "items"),
         both("本週讀書", "Study this week"), both("小時", "h"),
         both("這週 Novi 幫你做了", "Novi this week", "b"), both("排", "planned"), both("移", "moved"))),
    ("p-cal", "calendar", "排在你真正的空檔。", "Novi 會看 Apple 行事曆，排時間時避開已經有的事。",
     "Around your real calendar.", "Novi reads Apple Calendar and plans around what's already there.",
     '<div class="mock cal"><p class="busy"><b>13:00</b>%s</p><p class="novi-block"><b>19:00</b>%s<small>%s</small></p><p class="busy"><b>21:00</b>%s</p></div>' % (
         both("高爾夫練球", "Golf practice"), both("微積分複習", "Calculus review"), both("Novi 排的", "Planned by Novi"),
         both("社團會議", "Club meeting"))),
    ("p-lock", "alarm", "鎖定畫面上。", "下一件事的倒數，也看得到接下來是什麼。",
     "On your Lock Screen.", "A countdown to what's next, with what comes after.",
     '<div class="mock lock"><p class="lock-time">%s<b>9:41</b></p><div class="live"><img src="%s" width="76" height="76" alt=""><p>%s%s</p><strong>1:52:08</strong><i class="bar"><i></i></i>%s</div></div>' % (
         both("星期二", "Tuesday"), HEAD, both("化學小考", "Chemistry quiz", "b"), both("考試 · 15:30", "Exam · 15:30"),
         both("接著 17:00 練球", "Then 17:00 Practice", "small"))),
    ("p-ring", "tooth", "像鬧鐘一樣響。", "考試、作業和行程預設會響，不會被滑掉。",
     "Rings like an alarm.", "Exams, homework and plans ring by default, so they don't slip by.",
     '<div class="mock stack"><p class="note back"><img src="%s" width="76" height="76" alt=""><span><b>Novi</b><time>08:00</time>%s</span></p>'
     '<p class="note"><img src="%s" width="76" height="76" alt=""><span><b>Novi</b>%s%s</span></p></div>' % (
         HEAD, both("明天上午 10:00 生物期中考。", "Bio midterm tomorrow at 10:00 AM.", "em"),
         HEAD, both("現在", "now", "time"), both("1 小時後看牙醫，15:00。", "Dentist in 1 hour, 3:00 PM.", "em"))),
    ("p-money", "coffee", "記帳，自動整理。", "說花了多少或賺了多少，這個月自己算好。",
     "Money, sorted.", "Say what you spent or got paid. The month adds itself up.",
     '<div class="mock money"><p class="tot">%s%s%s</p><ul><li>%s<i style="--w:62%%"></i>%s</li><li>%s<i style="--w:26%%"></i>%s</li><li>%s<i style="--w:18%%"></i>%s</li></ul></div>' % (
         both("本月", "This month"), both("12,450 元", "$412.50", "b"), both("收入 15,000 元", "spent of $500 in", "small"),
         both("餐飲", "Food"), both("6,580", "$218", "b"), both("交通", "Transport"), both("2,760", "$92", "b"),
         both("娛樂", "Fun"), both("1,920", "$64", "b"))),
    ("p-focus", "moon", "動態島上的專注計時。", "開始讀書計時，一直看得到。",
     "Focus, on the Dynamic Island.", "Start a study timer and it stays in sight.",
     '<div class="mock island-mock"><p class="di"><img src="%s" width="76" height="76" alt="">%s<b>24:12</b></p></div>' % (
         HEAD, both("專注 · 生物", "Focus · Bio"))),
    ("p-goals", "milk", "每日小目標。", "喝水、閱讀、散步，在首頁打勾。",
     "Small daily goals.", "Water, reading, a walk. Tick them on Home.",
     '<div class="mock goals"><ul><li class="on"><i></i>%s</li><li class="on"><i></i>%s</li><li><i></i>%s<b>%s</b></li></ul></div>' % (
         both("閱讀 20 分鐘", "Read 20 minutes"), both("午餐後散步", "Walk after lunch"), both("喝水", "Water"), both("5／8", "5 of 8"))),
    ("p-grades", "books", "成績，附上計畫。", "AI 秘書把你和目標的差距，換算成每週讀書時間。",
     "Grades, with a plan.", "The AI secretary turns the gap to your target into weekly study time.",
     '<div class="mock grades"><p>%s<b>B</b>%s</p>%s</div>' % (
         both("生物", "Biology"), both("目標 A", "Target A", "em"), both("每週複習大約 3 小時就能達到。", "About 3 hours a week of review gets you there.", "p", "tip"))),
    ("p-lang", "passport", "五種語言。", "English、繁體中文、简体中文、日本語、한국어。",
     "Five languages.", "English, 繁體中文, 简体中文, 日本語 and 한국어.",
     '<div class="mock langs"><span>Dentist Thursday at 3</span><span>星期四三點看牙醫</span><span>星期四三点看牙医</span><span>木曜15時に歯医者</span><span>목요일 3시 치과</span></div>'),
]
panels = "\n".join(
    '        <li class="panel %s">\n          %s%s\n          %s\n          <img class="prop" src="assets/obj/%s.webp" width="320" height="320" alt="" loading="lazy">\n        </li>'
    % (cls, both(hz, he, "h3"), both(pz, pe, "p"), mock, prop) for cls, prop, hz, pz, he, pe, mock in PANELS)

# ---------- support answers ----------
MAIL = '<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL)
HOWTO_ZH = """<p>在首頁的「跟 Novi 說一件事…」或 Novi 分頁直接打字或用說的，不用加開頭：</p>
          <ul class="howto">
          <li><span class="tag t-homework">作業</span><code>英文作文 週五截止</code>、<code>化學報告 11/5</code></li>
          <li><span class="tag t-exam">考試</span><code>數學小考 下禮拜三</code></li>
          <li><span class="tag t-event">行程</span><code>明天 3點 練球</code></li>
          <li><span class="tag t-todo">待辦</span><code>記得買牛奶</code></li>
          <li><span class="tag t-expense">記帳</span><code>午餐 120</code></li>
          </ul>
          <p>查詢：<code>今天有什麼</code>、<code>這週有什麼</code>、<code>本月支出</code>。</p>"""
HOWTO_EN = """<p>Type or talk in &ldquo;Tell Novi something…&rdquo; on Home, or in the Novi tab. No command word needed:</p>
          <ul class="howto">
          <li><span class="tag t-homework">Homework</span><code>Essay due fri 3pm</code>, <code>Chem report 11/5</code></li>
          <li><span class="tag t-exam">Exam</span><code>Math quiz next wed</code></li>
          <li><span class="tag t-event">Event</span><code>tomorrow 3pm practice</code></li>
          <li><span class="tag t-todo">To-do</span><code>remember to buy milk</code></li>
          <li><span class="tag t-expense">Spending</span><code>lunch 12.5</code></li>
          </ul>
          <p>Ask: <code>today</code>, <code>this week</code>, <code>this month spending</code>.</p>"""
FAQ_ZH = [
    ("怎麼用？", HOWTO_ZH),
    ("判斷錯類型怎麼辦？", "<p>到該筆所在的列表點它，就能改類型、時間和備註。</p>"),
    ("提醒什麼時候來？", "<p>作業：截止前 1 天、前 2 小時。考試：前 3 天、前 1 天、前 1 小時。行程：前 1 小時和前 5 分鐘。每一種都能在「設定」改時間和次數。有日期的待辦：時間到。要先在「設定」開啟通知。</p>"),
    ("AI 秘書是什麼？", "<p>Novi 2.0 起，每個人都有免費的 AI 秘書。它看你接下來的行程、課業和行事曆，先把讀書和複習時間排好，撞期時建議新時段，沒做到的會幫你改時間，每週日排好下一週。每一項都要你按下確認才會加入或移動。2.0 以前的版本，AI 秘書屬於 Novi Pro。</p>"),
    ("資料會不會不見？", "<p>資料存在手機本機；移除 App 會一併刪除。開啟 iCloud 裝置備份可以跟著備份，也能在「我的 → 齒輪 → 資料與備份」免費把全部資料存成一個檔案。</p>"),
    ("換手機或重裝後，Novi Pro 不見了？", "<p>用同一個 Apple 帳號打開「我的 → 齒輪 → 我的方案」，按「恢復購買」，不會再收一次錢。</p>"),
    ("怎麼取消訂閱？", "<p>到 iPhone 的「設定 → Apple 帳號 → 訂閱」取消。這一期結束前仍可使用，之後 AI 回到免費版的用量，其他功能照常免費。</p>"),
    ("怎麼退款？", '<p>付款和退款都由 Apple 處理，請到 <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> 申請。詳見<a href="terms.html">使用條款</a>。</p>'),
    ("可以換語言嗎？", "<p>可以。「設定 → 語言」可選跟隨系統、繁體中文、简体中文、English、日本語或 한국어。</p>"),
    ("聯絡", "<p>問題與建議請來信 %s，通常會在幾天內回覆。有東西不正常的話，請附上 iPhone 型號和 iOS 版本。</p>" % MAIL),
]
FAQ_EN = [
    ("How do I use it?", HOWTO_EN),
    ("It picked the wrong type", "<p>Tap the item in its list to change the type, time and notes.</p>"),
    ("When do reminders arrive?", "<p>Homework: 1 day and 2 hours before. Exams: 3 days, 1 day and 1 hour before. Events: 1 hour and 5 minutes before. Each kind can be changed in Settings. Dated to-dos: at the time. Turn on notifications in Settings first.</p>"),
    ("What is the AI secretary?", "<p>From Novi 2.0, everyone gets the AI secretary, free. It looks at what's coming up, your schoolwork and your calendar, plans study and review time ahead, suggests a new time when plans clash, moves what you missed, and plans next week every Sunday. Nothing is added or moved until you confirm it. Before 2.0, the AI secretary comes with Novi Pro.</p>"),
    ("Will I lose my data?", "<p>Data lives on your phone; deleting the App deletes it. iCloud device backup includes it, and Me → gear → Data &amp; Backup saves everything to one file, free.</p>"),
    ("Novi Pro is gone after a new phone or a reinstall", "<p>With the same Apple Account, open Me → gear → My Plan and tap Restore purchases. You won't be charged again.</p>"),
    ("How do I cancel the subscription?", "<p>In iPhone Settings → Apple Account → Subscriptions. Pro works until the period ends; then the AI goes back to the free plan's use, and everything else stays free.</p>"),
    ("How do I get a refund?", '<p>Apple handles payments and refunds. Request one at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. See the <a href="terms.html">Terms of Use</a>.</p>'),
    ("Can I change the language?", "<p>Yes: Settings → Language, choose Follow system, 繁體中文, 简体中文, English, 日本語 or 한국어.</p>"),
    ("Contact", "<p>Questions and suggestions: %s. Replies usually within a few days. If something isn't working, include your iPhone model and iOS version.</p>" % MAIL),
]


def faq(items):
    return "\n".join('      <details%s>\n        <summary><h3>%s</h3></summary>\n        <div class="a">\n          %s\n        </div>\n      </details>'
                     % (" open" if i == 0 else "", q, a) for i, (q, a) in enumerate(items))


zh_faq, en_faq = faq(FAQ_ZH), faq(FAQ_EN)

# ---------- plans: the 2.0 app's own table (Pro.swift, PlanTable) ----------
PLANS = [
    ("", "免費", "Free",
     "Novi 2.0 起：AI 秘書、記事、提醒、課業、行事曆同步、課表（可拍照匯入）、成績、記帳、日記、專注計時和整個衣櫥，全部免費，不限筆數。AI 每天 %d 次。" % FREE_DAILY,
     "From Novi 2.0: the AI secretary, notes, reminders, schoolwork, calendar sync, timetable (photo import too), grades, spending, diary, focus timer and the whole wardrobe. All free, with no limit on entries. AI answers up to %d times a day." % FREE_DAILY),
    ("pro", "Novi Pro", "Novi Pro",
     "%s／月或 %s／年。一樣的 Novi，免費版約 %d 倍的 AI 用量，還有更強大的模型。" % (PRO_MONTH, PRO_YEAR, PRO_TIMES),
     "%s a month or %s a year. The same Novi, with about %d× the AI usage of Free and a more powerful model." % (PRO_MONTH, PRO_YEAR, PRO_TIMES)),
]
plans = "\n".join('        <div%s><dt>%s</dt><dd>%s</dd></div>' % (' class="%s"' % c if c else "", both(tz, te), both(dz, de))
                  for c, tz, te, dz, de in PLANS)

FACTS = [
    ("i-check", "每個計畫都由你確認。", "Novi 只提建議。你說好之前，什麼都不會加入或移動。",
     "You approve every plan.", "Novi suggests. Nothing is added or moved until you say yes."),
    ("i-lock", "不用帳號。", "你的紀錄存在你的 iPhone。", "No account.", "Your records stay on your iPhone."),
    ("i-toggle", "AI 先問過你。", "第一次使用會先徵求同意。內容經 Novi 的伺服器交給 Anthropic 的 Claude，伺服器不保存，也不會拿去訓練模型。",
     "AI asks first.", "Novi asks before the first time. What you send goes through Novi's server to Anthropic's Claude; the server doesn't keep it, and it isn't used to train models."),
]
facts = "\n".join('        <li>%s<p>%s%s</p></li>' % (icon(ic), both(bz, be, "b"), both(pz, pe)) for ic, bz, pz, be, pe in FACTS)

GUIDE = [("wave", "pose-wave", True), ("idle", "pose-idle", False), ("think", "pose-think", False), ("happy", "pose-happy", False),
         ("hoodie", "outfit-hoodie", False), ("pajamas", "outfit-pajamas", False), ("sleep", "pose-sleep", False)]
guide = "\n".join('    <img src="assets/novi3d/%s.webp" data-pose="%s"%s alt=""%s>' % (f, p, ' class="on"' if on else "", "" if i < 4 else ' loading="lazy"')
                  for i, (p, f, on) in enumerate(GUIDE))

SPRITE = """<svg width="0" height="0" class="sprite" aria-hidden="true" focusable="false">
  <symbol id="i-event" viewBox="0 0 24 24"><rect x="4" y="5.5" width="16" height="15" rx="3"/><path d="M4 10.5h16M8.5 3.5v4M15.5 3.5v4"/></symbol>
  <symbol id="i-exam" viewBox="0 0 24 24"><path d="m2.5 9.5 9.5-5 9.5 5-9.5 5-9.5-5Z"/><path d="M6.5 12v5c3.3 2.4 7.7 2.4 11 0v-5"/></symbol>
  <symbol id="i-homework" viewBox="0 0 24 24"><path d="M5 4.5h11a3 3 0 0 1 3 3v12H8a3 3 0 0 1-3-3v-12Z"/><path d="M5 16.5a3 3 0 0 1 3-3h11"/></symbol>
  <symbol id="i-expense" viewBox="0 0 24 24"><path d="M16.5 7.5c-.8-1.6-2.4-2.5-4.5-2.5-2.6 0-4.5 1.4-4.5 3.4 0 4.8 9.3 2.3 9.3 7.2 0 2-2 3.4-4.8 3.4-2.2 0-4-1-4.8-2.7M12 2.5v19"/></symbol>
  <symbol id="i-income" viewBox="0 0 24 24"><path d="M12 19V6M6.5 11.5 12 6l5.5 5.5"/><path d="M5 20.5h14"/></symbol>
  <symbol id="i-todo" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="5"/><path d="m8.5 12.2 2.4 2.4 4.8-5"/></symbol>
  <symbol id="i-check" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></symbol>
  <symbol id="i-move" viewBox="0 0 24 24"><path d="M4 8h13M13 4l4 4-4 4M20 16H7M11 12l-4 4 4 4"/></symbol>
  <symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6 6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/></symbol>
  <symbol id="i-lock" viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="3"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/></symbol>
  <symbol id="i-toggle" viewBox="0 0 24 24"><rect x="2.5" y="7" width="19" height="10" rx="5"/><circle cx="7.5" cy="12" r="2.6"/></symbol>
  <symbol id="i-mic" viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/></symbol>
  <symbol id="i-send" viewBox="0 0 24 24"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/></symbol>
  <symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
  <symbol id="i-spark" viewBox="0 0 24 24"><path d="M12 3.5c.7 4.3 2.9 6.6 7.5 7.5-4.6.9-6.8 3.2-7.5 7.5-.7-4.3-2.9-6.6-7.5-7.5 4.6-.9 6.8-3.2 7.5-7.5Z"/><path d="M19 3v3M17.5 4.5h3"/></symbol>
  <symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5.5v13M5.5 12h13"/></symbol>
</svg>"""

# Built here, not inside the f-string: Python 3.9 allows no backslashes in its braces.
examples = ('<button type="button" data-line lang="zh-Hant">今晚 8點 打給媽媽</button><button type="button" data-line lang="zh-Hant">午餐 120</button><button type="button" data-line lang="zh-Hant">買牛奶</button>'
            '<button type="button" data-line lang="en">Call Mom tonight 8pm</button><button type="button" data-line lang="en">Lunch $12</button><button type="button" data-line lang="en">Buy milk</button>')

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{TITLE_EN}</title>
<meta name="description" content="{DESC_EN}">
<link rel="canonical" href="https://heynovi.app/">
<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light">
<meta name="apple-itunes-app" content="app-id=6829156001">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Novi">
<meta property="og:title" content="{TITLE_EN}">
<meta property="og:description" content="{DESC_EN}">
<meta property="og:url" content="https://heynovi.app/">
<meta property="og:image" content="https://heynovi.app/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Novi, a small blue 3D robot, next to the words Your everyday AI agent.">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="zh_TW">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="assets/fonts/plus-jakarta-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="assets/favicon-64.png" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="site.css">
<script src="site.js" defer></script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Novi: AI Planner","operatingSystem":"iOS 17 or later","applicationCategory":"ProductivityApplication","url":"https://heynovi.app/","downloadUrl":"{STORE_URL}","image":"https://heynovi.app/assets/og.jpg","description":"{DESC_EN}","inLanguage":["zh-Hant","zh-Hans","en","ja","ko"],"offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"author":{{"@type":"Person","name":"Jerry Tai"}}}}
</script>
<script>/* Picks the language before the page paints: English first, 中文 remembered (site.js). */
(function () {{ var h = location.hash, s = null; try {{ s = localStorage.getItem("novi-lang"); }} catch (e) {{}}
var l = h === "#zh" ? "zh" : h === "#en" ? "en" : s === "zh" || s === "en" ? s : "en";
document.documentElement.dataset.lang = l; document.documentElement.lang = l === "zh" ? "zh-Hant" : "en"; }})();</script>
</head>
<body>
{SPRITE}

<a class="skip" href="#say">{both("跳到內容", "Skip to content")}</a>

<header class="nav" data-nav>
  <!-- The app icon is changing: every page reads it from this one file. -->
  <a class="brand" href="#top"><img src="assets/icon-80.webp" width="32" height="32" alt=""><span>Novi</span></a>
  <div class="nav-end">
    <nav aria-label="Sections">
      <a href="#say" class="wide">{both("怎麼用", "How it works")}</a>
      <a href="#more" class="wide">{both("功能", "Features")}</a>
      <a href="#try">{both("試試看", "Try it")}</a>
      <a href="#pricing" class="wide">{both("方案", "Pricing")}</a>
      <a href="#support">{both("支援", "Support")}</a>
    </nav>
    <div class="switch" role="group" aria-label="Language 語言">
      <button type="button" data-set-lang="zh">中文</button>
      <button type="button" data-set-lang="en">EN</button>
    </div>
  </div>
</header>

<main>
  <section class="journey" id="top" data-journey aria-labelledby="hero-h">
    <div class="stage" data-stage data-theme="day">
      <div class="hero-copy" data-copy>
        <h1 id="hero-h">{both("你的日常 AI 秘書。", "Your everyday AI agent.")}</h1>
        {both("Novi 懂你的一週。它會先排好、在你忘記前提醒你，生活大小事都幫你處理。你只要說好。", "Novi knows your week. It plans ahead, reminds you before you forget, and handles life's small stuff. You just say yes.", "p", "lead")}
        <div class="get">{store}{search}</div>
      </div>

      <div class="chips" aria-hidden="true" data-chips>
{chips}
      </div>

      <div class="bezel" aria-hidden="true" data-bezel></div>
      <div class="screen" data-screen aria-hidden="true">
        <div class="status"><b>9:41</b><span class="island"></span><span class="sig"><i></i><i></i><i></i><i></i></span></div>
        <div class="world" data-world>
          <div class="sky"><img class="sun" src="assets/obj/sun.webp" width="320" height="320" alt=""><img class="moon" src="assets/obj/moon.webp" width="320" height="320" alt=""></div>
          <div class="side week">
            <h3>{both("這週", "This week")}</h3>
            <ul>
{week}
            </ul>
          </div>
          <div class="side log">
            <p class="clock"><span class="day" data-day></span><b data-time>7:30</b><span class="ampm" data-ampm></span></p>
            <h3>{both("這週 Novi 幫你做了", "Novi this week")}</h3>
            <ol>
{log}
            </ol>
          </div>
          <div class="chat">
            <div class="banners">
{banners}
            </div>
            <div class="chat-head"><span class="av"><img src="{HEAD}" width="76" height="76" alt=""></span><p><b>Novi</b>{both("AI 秘書", "AI secretary")}</p></div>
            <ol class="thread">
{thread}
            </ol>
            <div class="compose"><span class="plus">{icon("i-plus")}</span><span class="typed" data-typed></span>{both("跟 Novi 說一件事…", "Tell Novi something…", "span", "ph")}<span class="mic">{icon("i-mic")}</span><span class="go">{icon("i-send")}</span></div>
          </div>
        </div>
      </div>

      <ol class="captions" data-captions>
{captions}
      </ol>
    </div>
  </section>

  <section class="say" id="say" aria-labelledby="say-h">
    <div class="wrap">
      <h2 id="say-h">{both("你可以這樣說。", "Things you can say.")}</h2>
      {both("像傳訊息給朋友一樣打或說，Novi 會判斷這是什麼、在什麼時候。", "Write or say it the way you'd text a friend. Novi works out what it is and when.", "p", "sub")}
      <ul class="lines">
{say}
      </ul>
    </div>
  </section>

  <section class="more" id="more" aria-labelledby="more-h" data-more>
    <div class="track-stage">
      <div class="more-head wrap">
        <h2 id="more-h">{both("不只是聊天。", "More than a chat.")}</h2>
        {both("Novi 在你 iPhone 的各個地方，不只在一個畫面裡。", "Novi lives across your iPhone, not just in one screen.", "p", "sub")}
      </div>
      <ul class="track" data-track>
{panels}
      </ul>
    </div>
  </section>

  <section class="try" id="try" aria-labelledby="try-h">
    <div class="wrap">
      <h2 id="try-h">{both("在這裡試試。", "Try it here.")}</h2>
      {both("打一件要做的事。在你的瀏覽器裡執行，不會送出。", "Type something you need to do. It runs in your browser; nothing is sent.", "p", "sub")}
      <div class="console" data-console>
        <ol class="out" data-thread aria-live="polite"></ol>
        <form class="composer" data-composer>
          <input data-input type="text" maxlength="80" autocomplete="off" autocapitalize="off" enterkeyhint="send">
          <button type="submit">{icon("i-send")}</button>
        </form>
        <div class="examples">{examples}</div>
      </div>
      {both("這是 Novi 判讀功能的簡化版。在 App 裡，AI 秘書還會幫你找時間。", "A simple version of Novi's reader. In the app, the AI secretary also finds the time for you.", "p", "note")}
    </div>
  </section>

  <section class="charge" id="privacy" aria-labelledby="charge-h">
    <div class="wrap">
      <h2 id="charge-h">{both("決定權在你。", "You stay in charge.")}</h2>
      <ul class="facts">
{facts}
      </ul>
      <p class="more-link"><a href="privacy.html">{both("閱讀完整隱私權政策", "Read the full privacy policy")}</a></p>
    </div>
  </section>

  <section class="pricing" id="pricing" aria-labelledby="price-h">
    <div class="wrap">
      <h2 id="price-h">{both("免費開始。", "Free to start.")}</h2>
      {both("Novi 免費下載。Novi 2.0 起，會先幫你排好時間的 AI 秘書也免費，每天 %d 次；2.0 以前的版本，AI 秘書屬於 Novi Pro。Novi Pro 有免費版約 %d 倍的 AI 用量，還有更強大的模型。各地價格以 App Store 顯示為準。" % (FREE_DAILY, PRO_TIMES), "Novi is free to download. From Novi 2.0, so is the AI secretary, the part that plans ahead for you, %d times a day; before 2.0, the AI secretary comes with Novi Pro. Novi Pro gives you about %d× the AI usage of Free and a more powerful model. The App Store shows the price for your region." % (FREE_DAILY, PRO_TIMES), "p", "sub")}
      <dl class="plans">
{plans}
      </dl>
      {both('訂閱會自動續訂，可隨時到 iPhone 的「設定 → Apple 帳號 → 訂閱」取消，這一期結束前仍可使用。退款由 Apple 處理，詳見<a href="terms.html">使用條款</a>。', 'The subscription renews automatically. Cancel any time in iPhone Settings → Apple Account → Subscriptions; it keeps working until the period ends. Apple handles refunds; see the <a href="terms.html">Terms of Use</a>.', "p", "fine")}
    </div>
  </section>

  <section class="end" aria-labelledby="end-h">
    <div class="wrap">
      <h2 id="end-h">{both("生活瑣事，交給 Novi。", "Hand Novi the small stuff.")}</h2>
      <div class="get">{store}{search}</div>
      {both("適用 iPhone，iOS 17 以上。", "For iPhone with iOS 17 or later.", "p", "fine")}
    </div>
    <img class="peek" src="assets/novi3d/pose-peek.webp" width="796" height="652" alt="" loading="lazy">
  </section>

  <section class="support" id="support" aria-labelledby="sup-h">
    <div class="wrap help">
      <div>
        <h2 id="sup-h">{both("需要幫忙？", "Need a hand?")}</h2>
        {both("找不到答案的話，來信 %s，通常幾天內回覆。" % MAIL, "Can&#39;t find it here? Write to %s. Replies usually come within a few days." % MAIL, "p", "sub")}
      </div>
      <div class="faq">
        <div id="zh" lang="zh-Hant">
{zh_faq}
        </div>
        <div id="en" lang="en">
{en_faq}
        </div>
      </div>
    </div>
  </section>
</main>

<footer class="foot">
  <div class="wrap">
    <p>© 2026 Jerry Tai · {both("App 語言：", "App languages: ")}繁體中文 · 简体中文 · English · 日本語 · 한국어<br>{both("Apple 與 Apple 標誌是 Apple Inc. 在美國及其他國家和地區註冊的商標。App Store 是 Apple Inc. 的服務標誌。", "Apple and the Apple logo are trademarks of Apple Inc., registered in the U.S. and other countries and regions. App Store is a service mark of Apple Inc.")}</p>
    <nav aria-label="Footer">
      <a href="privacy.html">{both("隱私權政策", "Privacy Policy")}</a>
      <a href="terms.html">{both("使用條款", "Terms of Use")}</a>
      <a href="#support">{both("支援", "Support")}</a>
    </nav>
  </div>
</footer>

<!-- Novi walks you down the page. Decorative: everything it shows is also in the words. -->
<div class="guide" aria-hidden="true" data-guide>
  <div class="bob"><div class="tilt" data-tilt>
{guide}
  </div></div>
  <span class="floor"></span>
</div>
</body>
</html>
'''
open(os.path.join(ROOT, "index.html"), "w").write(page)
print("index.html", len(page), "bytes")
