"""Builds every page of the site. Edit the details or text here, then run:  python build.py
The .html files are overwritten on each run, so make text changes in this file."""
import hashlib, pathlib, re

# ---- your details ----
BRAND = "Akriti"
EMAIL = "hello@example.com"   # TODO: your professional email
WHATSAPP = ""                 # digits with country code, e.g. "919800000000". Hidden while empty
CALENDAR = ""                 # booking calendar link. Hidden while empty
DOMAIN = "example.com"        # TODO: your domain, shown in the booking link example

HERE = pathlib.Path(__file__).parent
CTA = "Book a free consultation"
READY, DEV, SOON = "Demo available", "In development", "Coming soon"


def table(head, *rows):
    th = "<tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
    return "<table>" + th + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


def late(t): return f'<span class="late">{t}</span>'
def foot(a, b): return f"<footer><span>{a}</span><b>{b}</b></footer>"


TIMES = "".join(f'<span class="t" style="grid-row:{2 + i * 2}">{t}</span>' for i, t in enumerate(("10:00", "11:00", "12:00", "13:00")))

# slug, name, kind, headline, summary, status, sample screen title, sample screen, features, who it suits
PRODUCTS = [
    ("business-connect", "Business Connect", "Private team messaging", "Staff messaging on accounts your company owns",
     "One-to-one chats, groups and file sharing. When someone leaves, their account and the files stay with you.", DEV, "Sales group",
     '<div class="chat"><p><b>Arun</b><br>Is the new price list ready?</p><p class="you">Yes, attaching it now<br><b>Price list, October.pdf</b></p><p><b>Arun</b><br>Got it, sending to the client</p><p><b>Priya</b><br>Use page 2 for the bulk rates</p></div>' + foot("6 people in this group", "Managed by Maya"),
     [("Accounts", "You create and remove staff accounts. Access ends the day someone leaves."),
      ("Chats and groups", "Direct messages, plus groups for a team, a branch or a project."),
      ("Files", "Documents stay in the company conversation, not on personal phones."),
      ("Privacy", "Encryption, role-based access and separate data for each company are part of the design. Staff can see what administrators are able to view.")],
     "Companies whose work talk is spread across personal messaging apps."),
    ("ai-genie", "AI Genie", "Assistant for your business", "Answers from your own handbook, price list and files",
     "Staff ask a question in plain language and get the answer with the page it came from. It can also set tasks and reminders.", SOON, "Ask Genie",
     '<div class="chat"><p class="you">How many leave days do we get?</p><p>18 a year. Give two days\' notice for anything longer than one day.</p><p class="src">Staff handbook, page 6</p><p class="you">Remind the team about Friday\'s stock count</p><p>Reminder written for Thursday 5 pm. Send it?</p></div>',
     [("Your documents", "Answers come from the files you give it, with the source shown."),
      ("Questions", "Staff ask instead of searching folders or interrupting a colleague."),
      ("Tasks", "A request can become a task or a reminder."),
      ("Your tools", "It can be connected to software you already use.")],
     "Teams that answer the same questions every week."),
    ("smart-crm", "Smart CRM", "Customers, leads and follow-ups", "Every lead, who owns it and what happens next",
     "Customer records, sales and follow-ups in one list, with a dashboard set up around the numbers you check.", DEV, "Open leads",
     table(("Lead", "Stage", "Owner", "Next step"), ("Harbour Dental", "Quoted", "Arun", "Call Thursday"), ("Nisha Rao", "New", "Priya", late("Reply today")),
           ("Corner Gym", "Demo", "Arun", "Friday 3 pm"), ("Fig &amp; Oak Café", "Quoted", "Maya", "Send terms"), ("Daniel Weiss", "New", "Priya", "Call Monday")) + foot("Won in October", "7 of 23"),
     [("Customer records", "Contact details, history and notes on one page."),
      ("Leads", "Where each enquiry came from and who is handling it."),
      ("Follow-ups", "Reminders and messages that go out on their own."),
      ("Reports", "What is moving and what has been sitting too long.")],
     "Businesses that track customers in a spreadsheet, a notebook and three inboxes."),
    ("smart-booking", "Smart Booking", "Appointments and payments", "Bookings and payments from one link",
     "Customers see which staff are free, pick a time and get a reminder. You get a calendar without double bookings.", DEV, "Friday 16 October",
     '<div class="day"><span class="h" style="grid-area:1/2">Maya</span><span class="h" style="grid-area:1/3">Arun</span>' + TIMES
     + '<span class="b" style="grid-area:2/2/4/3">Haircut<br>Priya N.</span><span class="b new" style="grid-area:5/2/8/3">Color and cut<br>Leah B.<br>Booked just now, paid</span><span class="b" style="grid-area:3/3/5/4">Beard trim<br>Sam T.</span><span class="b" style="grid-area:7/3/9/4">Haircut<br>Daniel W.</span></div>',
     [("Online booking", "Customers choose a service and a time when your staff are free."),
      ("Calendar", "Every appointment in the business, in one view."),
      ("Reminders", "Customers get a message before the appointment, on WhatsApp if you prefer."),
      ("Payments", "Take payment with the booking.")],
     "Salons, spas, clinics, trainers and anyone else who works by appointment."),
    ("smart-workforce", "Smart Workforce", "Attendance and payroll", "From punch-in to salary slip",
     "Attendance, leave and overtime feed straight into payroll, so nobody adds up hours at the end of the month.", READY, "Attendance, Friday",
     table(("Name", "In", "Out", "Overtime"), ("Maya Shah", "08:58", "18:30", "0:30"), ("Arun Mehta", late("09:41"), "18:00", "0:00"),
           ("Priya Nair", "08:55", "19:45", "1:45"), ("Omar Khan", "On leave", "", "")) + foot("Salary slips for September", "Ready to review"),
     [("Attendance", "Punch-in and punch-out for every employee."),
      ("Leave", "Requests, approvals and balances together."),
      ("Payroll", "Pay worked out from attendance, leave and overtime."),
      ("Salary slips", "One for each employee, each month.")],
     "Growing teams where someone still works out salaries by hand."),
    ("smart-assessment", "Smart Assessment", "Online exams for hiring and training", "Timed exams that mark themselves",
     "Set the paper, send the link and get a ranked list of candidates when the time is up.", READY, "Accounts assistant, question 12 of 30",
     '<div class="quiz"><p>A $480 invoice has 25% tax added. What is the total?</p><span>$505</span><span class="pick">$600</span><span>$625</span></div>'
     + table(("Rank", "Candidate", "Score"), ("1", "Leah Brandt", "92"), ("2", "Tomas Vega", "88"), ("3", "Hana Park", "85")),
     [("Papers", "Build an exam for a job, a class or a course."),
      ("Timing", "The clock and the submission are handled for you."),
      ("Results", "Scores are ready when the exam ends, and export to Excel."),
      ("Leaderboard", "Candidates in order of score.")],
     "Recruiters, institutes and training teams testing groups of people."),
]

SERVICES = [
    ("Custom SaaS", "A software product of your own, designed and built end to end."),
    ("Websites and portals", "Business websites, customer portals and web applications."),
    ("Mobile apps", "Android and other mobile apps."),
    ("AI and machine learning", "Assistants, OCR and models adjusted to your data."),
    ("Business automation", "Workflows, notifications and the links between your systems."),
    ("Dashboards and reports", "Your numbers in one place, updated without copy and paste."),
    ("Cloud and API integration", "Connecting the software, databases and tools you already have."),
    ("Chatbots", "For customer support and for questions inside the company."),
]

INDUSTRIES = [
    ("salons", "Salons and spas", "Clients book from your Instagram or WhatsApp link. Fewer missed calls, no double bookings.", ["smart-booking", "smart-crm"]),
    ("clinics", "Clinics", "Appointments, reminders and staff schedules in one calendar.", ["smart-booking", "smart-workforce"]),
    ("education", "Education", "Timed exams, results on the day and attendance for staff.", ["smart-assessment", "smart-workforce"]),
    ("retail", "Retail", "Customer records, shifts and payroll without the paper.", ["smart-crm", "smart-workforce"]),
    ("fitness", "Fitness centers", "Class and trainer bookings online, and a follow-up for each new enquiry.", ["smart-booking", "smart-crm"]),
    ("real-estate", "Real estate", "Every lead has an agent, a next step and a reminder.", ["smart-crm", "ai-genie"]),
    ("consultancies", "Consultancies", "Client calls booked online, past work easy to search, client talk kept private.", ["smart-booking", "ai-genie", "business-connect"]),
    ("restaurants", "Restaurants", "Shifts, overtime and salary slips for the whole team.", ["smart-workforce"]),
    ("startups", "Startups", "Start with a ready product and add custom software when you outgrow it.", ["smart-crm", "ai-genie"]),
]

STEPS = [
    ("Free consultation", "You show us how the business runs and where it gets stuck."),
    ("Plan", "We suggest one of our products, or custom software if that fits better."),
    ("Build", "We design and develop what you agreed to."),
    ("Test and launch", "We check that it works, that it is secure and that people can use it."),
    ("Support", "Maintenance, updates and help, depending on your plan."),
]

# tab, name, problem, what was built, skills, link
PROJECTS = [
    ("Exams", "Assessment portal", "Running an exam for a group means papers, timers and marking", "An online platform with timed exams, automatic results and Excel reports. More than 100 people have used it.", "Platform development, reporting", "smart-assessment.html"),
    ("HR", "HR management system", "On payday, attendance, leave and overtime are in three different places", "One system from punch-in to payroll calculation and salary slip.", "Payroll and workforce automation", "smart-workforce.html"),
    ("Chat", "Private communication app", "Work conversations and files end up on personal accounts", "A messaging app where the company controls the accounts, groups and files.", "Enterprise communication", "business-connect.html"),
    ("OCR", "OCR research project", "How well text is read from an image depends on the model you pick", "A study that compares OCR models with each other.", "AI model evaluation and research", "services.html"),
]

FAQS = [
    ("Should I take a ready product or custom software?", "If one of our products does what you need, start there. If your process is unusual, we build around it. We can work out which in the free consultation."),
    ("Which products can I see today?", " and ".join(p[1] for p in PRODUCTS if p[5] == READY) + " are ready for a demo. The others are still being built, and you can ask for early access."),
    ("How much does it cost?", "It depends on the product, how many people will use it and any custom work. Tell us what you need and we'll send a quote."),
    ("Do you work with clients abroad?", "Yes. We quote international clients in US dollars."),
    ("What happens after launch?", "We maintain it, update it and answer your questions. How much of that you get depends on the plan you choose."),
]

# customer reviews: (what they said, name, business). Real ones only.
# TODO: these are placeholders, replace them before the site goes public
REVIEWS = [
    ("Add a review from a Smart Workforce customer here", "Customer name", "Business name"),
    ("Add a review from a Smart Assessment customer here", "Customer name", "Business name"),
    ("Add a review from a custom software client here", "Customer name", "Business name"),
]

# homepage walkthrough: the main features and the product each one belongs to
FEATURES = [("Online booking", "smart-booking"), ("Customers and leads", "smart-crm"), ("HR and payroll", "smart-workforce"), ("Team messaging", "business-connect")]

# hero: time, what happened, color of its card, the card
DAY = [
    ("08:58", "Maya and Omar punch in", "", "<b>Attendance</b><big>2 of 4 in</big><p><span>Maya Shah</span>08:58</p><p><span>Omar Khan</span>08:58</p>"),
    ("09:20", "An enquiry comes in from the website", "manila", "<b>New lead</b><big>Harbour Dental</big><p><span>Owner</span>Arun</p><p><span>Next step</span>Call back today</p>"),
    ("10:05", "Priya books a haircut for 4 pm", "leaf", "<b>Booking</b><big>4:00 pm, haircut</big><p><span>Customer</span>Priya N.</p><p><span>Reminder</span>3:00 pm</p>"),
    ("11:40", "Leah finishes her hiring test", "sand", "<b>Test result</b><big>92 out of 100</big><p><span>Candidate</span>Leah Brandt</p><p><span>Rank</span>1 of 3</p>"),
    ("13:30", "Omar asks for Friday off", "sun", "<b>Leave request</b><big>Friday 16 October</big><p><span>From</span>Omar Khan</p><span class=\"ok\">Approve</span>"),
    ("14:15", "Arun shares the new price list", "", "<b>Sales group</b><big>Price list, October</big><p><span>Shared by</span>Arun</p><p><span>Seen by</span>5 of 6</p>"),
]

# loose messages that fly into one card, and what becomes of each
NOTES = [
    ("Can someone send the reminders again?", "Sent on their own"),
    ("Which sheet has the latest numbers?", "On the dashboard"),
    ("Did anyone tell the client?", "Told at 11:20"),
    ("Is 4 pm on Friday free?", "Booked and paid"),
    ("Why does payroll take two days?", "Added up already"),
    ("Can I take Friday off?", "Waiting for your OK"),
]

LINKS = [("index.html", "Home"), ("products.html", "Products"), ("services.html", "Services"), ("industries.html", "Industries"), ("about.html", "About")]
BY_SLUG = {p[0]: p for p in PRODUCTS}


# ---- shared pieces ----
def win(p): return f'<div class="win" aria-hidden="true"><header><b>{p[6]}</b><span class="soft">Example</span></header>{p[7]}</div>'
def btn(text, href, cls=""): return f'<a class="btn {cls}" href="{href}">{text}</a>'
def link(text, href): return f'<a class="link" href="{href}">{text}</a>'
def head(title, lead): return f'<section class="head"><div class="wrap"><h1>{title}</h1><p class="lead">{lead}</p></div></section>'
def rows(items): return '<div class="rows">' + "".join(f'<div><h3>{n}</h3><p class="soft">{d}</p></div>' for n, d in items) + "</div>"
def process(): return '<ol class="process">' + "".join(f'<li><h3>{n}</h3><p class="soft">{d}</p></li>' for n, d in STEPS) + "</ol>"


def ticker(items):
    def names(extra=""): return "".join(f'<a href="industries.html#{s}"{extra}>{n}</a>' for s, n, *_ in items)
    return "<div>" + names() + names(' aria-hidden="true" tabindex="-1"') * 3 + "</div>"


CUSTOM = f'<p class="after">Need something that isn\'t on this list? We can build it for you. {link("Tell us about it", "contact.html")}</p>'


def folders():
    return '<div class="folders">' + "".join(
        f'<article class="folder" style="--i:{i}"><div class="fold"><span class="tab">{tab}</span><div class="sheet"><div><p class="name">{name}</p><h3>{prob}</h3></div><dl><dt>What we built</dt><dd>{built}</dd><dt>What it took</dt><dd>{cap}</dd><dd>{link("See more", href)}</dd></dl></div></div></article>'
        for i, (tab, name, prob, built, cap, href) in enumerate(PROJECTS)) + "</div>"


def closing():
    return f'''<section class="green"><div class="wrap"><h2>Tell us how your business runs today</h2>
<p class="lead">We'll tell you which parts software can take over, and whether you need a product or something custom. The first call is free.</p>
<div class="actions">{btn(CTA, "contact.html")}</div></div></section>'''


def page(file, title, desc, body, cta=True):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == file else ""}>{t}</a>' for h, t in LINKS)
    ver = hashlib.md5((HERE / "style.css").read_bytes() + (HERE / "site.js").read_bytes()).hexdigest()[:8]
    contact = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' + (f'<a href="https://wa.me/{WHATSAPP}">WhatsApp</a>' if WHATSAPP else "")
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {BRAND}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23034f46'/%3E%3Cpath d='M11 6v20' stroke='%23ffa946' stroke-width='2'/%3E%3Cpath d='M15 11h11M15 16h11M15 21h7' stroke='%23ffffeb' stroke-width='2'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={ver}">
</head>
<body>
<header class="bar"><div class="wrap">
<a class="logo" href="index.html" aria-label="{BRAND} home">{BRAND}</a>
<nav aria-label="Main">{nav}</nav>
<a class="btn" href="contact.html"><span class="long">{CTA}</span><span class="short">Contact us</span></a>
<details class="menu"><summary>Menu</summary><nav aria-label="Mobile">{nav}</nav></details>
</div></header>
<main>
{body}
{closing() if cta else ""}
</main>
<footer>
<div class="wrap foot">
<p class="big">Smart software.<br>Simpler business.</p>
<nav aria-label="Products"><b>Products</b>{"".join(f'<a href="{p[0]}.html">{p[1]}</a>' for p in PRODUCTS)}</nav>
<nav aria-label="Company"><b>Company</b><a href="about.html">About us</a><a href="services.html">Services</a><a href="portfolio.html">Portfolio</a><a href="contact.html">Contact</a>{contact}</nav>
<nav aria-label="Legal"><b>Legal</b><a href="legal.html#privacy">Privacy policy</a><a href="legal.html#terms">Terms of service</a><a href="legal.html#refunds">Refund policy</a><a href="legal.html#security">Data security</a></nav>
</div>
<p class="wrap copy-line">© 2026 {BRAND}</p>
</footer>
<script src="site.js?v={ver}"></script>
</body>
</html>
'''
    (HERE / file).write_text(html, encoding="utf-8", newline="\n")


# ---- homepage ----
page("index.html", "Software for small businesses",
     "Booking, customer, payroll and team messaging software for small and medium businesses, plus custom software built to order.", f'''
<section class="hero"><div class="wrap">
<h1>We build the software small businesses run on</h1>
<p class="lead">{BRAND} is a technology company. We make products for bookings, customers, payroll and team messaging, and build custom software to order.</p>
<div class="actions">{btn("Book a demo", "contact.html")}{btn("See the products", "products.html", "quiet")}</div>
<div class="live" role="img" aria-label="Example of a working day. Each thing that happens becomes a record: attendance, a lead, a booking, a test result, a leave request and a shared file">
<ol class="lines">{"".join(f'<li data-age="{(3 - i) % 6}"><time>{t}</time><span>{a}</span></li>' for i, (t, a, *_) in enumerate(DAY))}</ol>
<div class="pile">{"".join(f'<div class="{c}" data-age="{(3 - i) % 6}">{h}</div>' for i, (_, _, c, h) in enumerate(DAY))}</div></div>
</div><button class="stop" hidden>Pause</button></section>

<section class="tight"><div class="wrap aside"><h2>What we do</h2>{rows([
    ("Our company", f"We work with small and medium businesses. We start with how yours already runs, and build around it.<br>{link('About us', 'about.html')}"),
    ("Our services", f"Custom software, websites, mobile apps, AI and business automation.<br>{link('See our services', 'services.html')}"),
    ("What we offer", f"Our own products, setup for your team, and support after launch.<br>{link('See the products', 'products.html')}")])}</div>
<div class="ticker">{ticker(INDUSTRIES)}</div></section>

<section class="dark" id="reviews"><div class="wrap"><h2>What our customers say</h2>
<div class="reviews">{"".join(f'<figure><blockquote>{q}</blockquote><figcaption><b>{n}</b><br>{b}</figcaption></figure>' for q, n, b in REVIEWS)}</div></div></section>

<section class="gather"><div class="stage">
<h2 class="ask">If your week sounds like this, we can help</h2>
<div class="inbox"><header><b>Today</b><span class="soft">Example</span></header>
<ol>{"".join(f'<li style="--i:{i}"><q>{q}</q><em>{a}</em></li>' for i, (q, a) in enumerate(NOTES))}</ol></div>
<div class="tell"><h2>One place for all of it</h2><p class="lead">Bookings, customers, payroll and team messages are the main things we take care of.</p></div>
</div></section>

<section class="feat" id="features" aria-label="Main features"><div class="feat-in">
<svg class="ribbon" viewBox="0 0 1280 720" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M-60 560C160 420 220 700 420 610S560 140 800 170s60 330 260 300 120-300 300-330"/></svg>
<div class="feat-nav">{"".join(f"<button>{f}</button>" for f, _ in FEATURES)}</div>
<div class="steps">{"".join(f'<article class="step">{win(p)}<div><p class="name">{f}</p><h3>{p[3]}</h3><p class="soft">{p[4]}</p><p>{link(f"More about {p[1]}", p[0] + ".html")}</p><p class="small soft">{p[5]}</p></div></article>' for f, p in ((f, BY_SLUG[s]) for f, s in FEATURES))}</div>
</div></section>
''')

# ---- products ----
page("products.html", "Products", "Our software products for small and medium businesses.",
     '<section class="head"><div class="wrap"><h1>Products</h1><div class="names">'
     + "".join(f'<a href="{p[0]}.html">{p[1]}</a>' for p in PRODUCTS) + "</div></div></section>", cta=False)

BOOKING_EXTRA = f'''<section class="tight"><div class="wrap aside"><h2>Your own booking page</h2>
<div><p>Each business gets its own dashboard, branding and customer data. Put your link on Instagram, WhatsApp or your website. Customers book in the browser, with no app to install.</p>
<p style="margin-top:20px"><span class="url">booking.{DOMAIN}/beauty-salon</span></p></div></div></section>'''

for p in PRODUCTS:
    slug, name, kind, title, summary, st, _, _, feats, fit = p
    ask = "Book a demo" if st == READY else "Request early access"
    page(f"{slug}.html", f"{name}: {kind}", summary, f'''
<section class="head split"><div class="wrap"><div><p class="name">{name}</p><h1>{title}</h1><p class="lead">{summary}</p>
<div class="actions">{btn(ask, f"contact.html?for={slug}")}<span class="small soft">{st}</span></div></div>{win(p)}</div></section>
<section class="tight"><div class="wrap aside"><div><h2>What it does</h2><p class="name" style="margin:32px 0 4px">Who it suits</p><p class="soft">{fit}</p></div>{rows(feats)}</div></section>
{BOOKING_EXTRA if slug == "smart-booking" else ""}
<section class="tight"><div class="wrap"><h2>Other products</h2><div class="words">{"".join(f'<a href="{o[0]}.html">{o[1]}</a>' for o in PRODUCTS if o is not p)}</div></div></section>''')

# ---- company pages ----
page("services.html", "Services", "Custom SaaS, websites, mobile apps, AI, automation, dashboards and integrations.",
     head("Services", "Custom software made to your requirements, for everything a ready product can't do.")
     + f'<section class="tight"><div class="wrap">{rows(SERVICES)}{CUSTOM}</div></section>'
     + f'<section class="tight"><div class="wrap"><h2>How a project goes</h2>{process()}</div></section>'
     + f'''<section class="tight" id="pricing"><div class="wrap"><h2>What it costs</h2>
<p class="lead">We quote each business separately. The price depends on the product, the number of people using it and any custom work.</p>
<div class="plans">
<div><h3>Subscription</h3><p class="soft">Booking, CRM and basic automation, paid monthly.</p></div>
<div><h3>Business Pro</h3><p class="soft">Adds AI integrations, advanced automation and more team members.</p></div>
<div><h3>Custom development</h3><p class="soft">Your own software or mobile app, a private platform for your company, or an AI project. Quoted per project.</p></div>
</div><div class="actions">{btn("Ask for a quote", "contact.html")}</div></div></section>
<section class="tight"><div class="wrap aside"><h2>Common questions</h2>
<div class="faq">{"".join(f'<details name="faq"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQS))}</div></div></section>''')

page("industries.html", "Industries", "Software for salons, clinics, education, retail, fitness, real estate, consultancies, restaurants and startups.",
     head("Who we build for", "Where we would start in each kind of business. If yours isn't here, ask us.")
     + '<section class="tight"><div class="wrap"><div class="rows">' + "".join(
         f'<div id="{s}"><h3 style="font-size:32px;line-height:36px">{n}</h3><div><p class="soft">{d}</p><p style="margin-top:8px;display:flex;flex-wrap:wrap;gap:4px 20px">'
         + "".join(link(BY_SLUG[x][1], f"{x}.html") for x in ps) + "</p></div></div>" for s, n, d, ps in INDUSTRIES) + "</div></div></section>")

page("portfolio.html", "Portfolio", "Projects we have worked on: exams, HR, private messaging and OCR research.",
     head("Projects", "Four things we have worked on, what the problem was and what we made.")
     + f'<section class="dark" style="padding-top:8px"><div class="wrap">{folders()}</div></section>')

page("about.html", "About us", "A technology company making software for growing businesses.",
     head("We make business software for small and growing teams", "A technology company with its own products and a custom software service.")
     + '''<section class="dark"><div class="wrap"><div class="prose">
<p class="big">We develop SaaS platforms, applications that use AI, and automation for everyday business operations.</p>
<p class="big" style="margin-top:24px">Software like this has usually been built for large companies, with the complexity and the price that come with it. We want growing businesses to have it too.</p>
<p class="big" style="margin-top:24px">So we start with how your business already works, and build around it.</p></div></div></section>'''
     + f'''<section><div class="wrap aside"><h2>Worth knowing</h2><div>{rows([
         ("Your data stays separate", "Each customer's data is kept apart, and access is given by role."),
         ("We say what is finished", "Every product page says whether it is ready for a demo, in development or coming soon."),
         ("We prefer demos to slides", "If it works, we would rather show you.")])}<p class="after">{link("See our projects", "portfolio.html")}</p></div></div></section>''')

options = '<option data-id="custom">Custom software development</option>' + "".join(f'<option data-id="{p[0]}">{p[1]}</option>' for p in PRODUCTS) + "<option>Not sure yet</option>"
budgets = "".join(f"<option>{b}</option>" for b in ("Not sure yet", "Under $500", "$500 to $2,000", "$2,000 to $5,000", "Over $5,000"))
page("contact.html", "Contact", "Request a free consultation.", f'''
<section class="head split top"><div class="wrap"><div><h1>Tell us about your business</h1>
<p class="lead">Say what you do and what takes up too much time. We'll reply with a suggestion and a time to talk.</p>
<p class="after">Or write to {link(EMAIL, f"mailto:{EMAIL}")}</p>
{f'<p style="margin-top:12px">{link("Message us on WhatsApp", f"https://wa.me/{WHATSAPP}")}</p>' if WHATSAPP else ""}
{f'<p style="margin-top:12px">{link("Pick a time in our calendar", CALENDAR)}</p>' if CALENDAR else ""}</div>
<form action="mailto:{EMAIL}" method="post" enctype="text/plain">
<label>Full name<input name="Name" autocomplete="name" required></label>
<label>Business email<input name="Email" type="email" autocomplete="email" required></label>
<label class="wide">Company name<input name="Company" autocomplete="organization"></label>
<label>Solution you need<select name="Solution">{options}</select></label>
<label>Estimated budget<select name="Budget">{budgets}</select></label>
<label class="wide">Your requirements<textarea name="Requirements" required></textarea></label>
<button class="btn wide">Request free consultation</button>
<p class="wide small soft">This opens your email app with the message filled in, ready for you to send.</p>
<p class="wide sent" role="status" hidden>Check your email app for the message and press send. If nothing opened, write to {EMAIL}.</p>
</form></div></section>''', cta=False)

page("legal.html", "Legal", "Privacy, terms, refunds and data security.", f'''
<section class="head"><div class="wrap"><div class="prose"><h1>Legal</h1><p class="lead">These are drafts. We will finalize them before taking on customers through this site.</p>
<h2 id="privacy">Privacy policy</h2><p>This website does not set its own cookies or use analytics. The contact form opens your own email app, so we receive your details only when you send that email. We use them to reply to you.</p><p>Fonts are loaded from Google Fonts, which means Google receives your IP address when a page loads. To ask what we hold about you or have it deleted, write to {EMAIL}.</p>
<h2 id="terms">Terms of service</h2><p>This website describes our products and services. It is not an offer or a contract. Work starts only after both sides agree in writing on scope, price and timelines.</p><p>Products marked “In development” or “Coming soon” may change before release.</p>
<h2 id="refunds">Refund policy</h2><p>Nothing is sold directly on this website. Refund terms for a subscription or project will be stated in its written agreement, before any payment.</p>
<h2 id="security">Data security</h2><p>We design our products around encryption, role-based access and separate data for each business. If you find a security problem, write to {EMAIL}.</p></div></div></section>''', cta=False)


# ---- check: every internal link and anchor must exist ----
pages = {f.name: f.read_text(encoding="utf-8") for f in HERE.glob("*.html")}
for name, html in pages.items():
    for href in re.findall(r'href="([^"]*)"', html):
        if re.match(r"https?:|mailto:|data:", href): continue
        target, _, anchor = href.partition("#")
        target = target.split("?")[0] or name
        assert (HERE / target).exists(), f"{name}: missing {href}"
        assert not anchor or f'id="{anchor}"' in pages[target], f"{name}: missing anchor {href}"
print(f"Built {len(pages)} pages, all links OK")
if todo := sum(r[0].startswith("Add a review") for r in REVIEWS): print(f"Reminder: {todo} placeholder reviews on the homepage")
