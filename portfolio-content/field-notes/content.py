"""Public copy and destinations for Ronny Donkor's portfolio."""
MAIL = "mailto:ronnydonkor7@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/ronny-donkor-0a6402304/"
GITHUB = "https://github.com/ronnydonkor7-coder"
LAB_REPORT = "/assets/evidence/sentinel-soc-report.v11.html"
LAB_MAP = "/assets/evidence/sentinel-architecture.v9.svg"
LAB_NETWORK = "/assets/evidence/sentinel-investigation.v10.html"
LAB_BOOK = "/projects/security-lab"
RAREST = "https://rarestfashionofficial.com"
GOLDEN = "https://goldenchyldclothing.com"

HOME = {
    "title": "Different Place. Same Me.",
    "intro": "I’m Ronny Donkor, a cybersecurity student in Ohio. I fix computers, troubleshoot networks, and run a security lab at home. When I want to understand what a system is doing, that’s where I start.",
    "caption": "The airplane window from the first version of Hello World. I kept it.",
    "work_title": "What I’ve been building.",
    "work": "SENTINEL-X is where I practice security. The two storefronts came from people I know who needed a place for their clothes online. All three gave me something real to figure out.",
    "story_title": "I used to work in procurement.",
    "story": "Back then, when a delivery got held up, I knew who to call. Starting over meant being the person asking basic questions again. That part took some getting used to.",
    "now_title": "Avercairn, in progress.",
    "now": "I’m working with a partner on software for home healthcare agencies. Right now I’m following a new agency through signup and access approval on AWS.",
}
STORY = {
    "title": "My story", "display": "Starting over in Ohio.",
    "intro": "I missed knowing my way around. At work, I knew who to call when a delivery was late. Outside of work, there were people I could see without having to plan a call. Moving meant leaving both behind.",
    "sections": [
        ("Being new again", "I went from working in procurement to studying cybersecurity at Walsh University. I still knew how to follow up when something didn’t make sense. I just had a different set of questions, and for a while even the vocabulary was new."),
        ("The help desk helped", "At the Walsh help desk, someone would come in with a laptop that wouldn’t get on Wi-Fi. They had somewhere else to be. I learned to ask what had worked before, check one thing at a time, and explain what I’d tried in plain English."),
        ("Why I kept the lab", "At GridWire PC, I get my hands on the machines themselves. At home, I get to stay with a question a little longer. Once I saw Linux deny a file read, I wanted to know if I could find that exact event on the monitoring side. That became one of my SENTINEL-X case notes."),
        ("Where I’m headed", "I’d like to work on a networking or security operations team. I want to learn from someone who can look at the same alert I’m looking at and explain what they’d check next. I have more questions now than when I started. I’m glad I do."),
    ],
}
MAKING = {
    "title": "The Making Of", "display": "What I wrote down.",
    "intro": "I forget the details of a build faster than I expect. These are three decisions I want to be able to explain when someone asks me how I got there.",
    "entries": [
        ("SENTINEL-X", "An alert needs a match.", "Linux recorded a denied read. Wazuh showed an alert. To tell whether they belonged together, I looked for the audit event identifier on both sides. One record matched. That’s the detail I put in the case notes.", "Read the endpoint report", LAB_REPORT),
        ("RAREST FASHION", "A color can have stock and still be out of your size.", "I made the size choice part of the availability check. The page can show someone what’s on the rack, and the server checks their choice again before opening Stripe Checkout.", "See the inventory decision", "/projects/rarest"),
        ("Golden Chyld Clothing", "A different cut for a phone.", "A campaign shot framed for a wide screen needs another look on a phone. I made a vertical edit so the garment stayed in frame, then gave each version a matching still for the moment before the film loads.", "See the campaign work", "/projects/golden-chyld"),
    ],
    "more": "I kept the little Hello, World! exercise from the first site. You can run the example, fix a typo, and see the output change.",
}
PROJECTS = {
    "title": "Projects", "display": "Things I can show you.",
    "intro": "Start with the lab if you want to see how I investigate. The storefronts show a different part of my work, from keeping track of a single size to making a campaign film work on a phone.",
}
CASES = {
    "lab": {
        "name": "SENTINEL-X", "route": "/projects/sentinel-x", "kind": "Security & networking", "status": "Ongoing home lab",
        "summary": "I traced an event from a Raspberry Pi into Wazuh and kept the evidence that tied the two records together.",
        "intro": "Linux said “Permission denied.” I wanted to see what that same moment looked like from the other end of my home lab.",
        "sections": [
            ("What I wanted to know", "A red alert on a dashboard tells me where to look. I wanted to know whether I could trace it back to the exact thing that happened on a machine I control."),
            ("How I built it", "I run an Ubuntu virtual machine on my Windows laptop. Suricata records network events on Ubuntu. A Wazuh agent sends endpoint events from my Raspberry Pi 5 to the manager. That gives me two different views of the lab. For this case I followed the Pi’s Linux audit record into Wazuh."),
            ("What I found", "On November 17, 2026, an ordinary user’s file read was denied. I searched for its audit identifier in Wazuh and found exactly one matching alert. Across that day’s controlled endpoint tests, I verified seven alerts and rehearsed handling a harmless file. The day before, I matched five separate network event pairs."),
            ("What I’m learning", "A matching event ID lets me make a fairly precise claim. For some of the other tests I only had the machine, the command, and a short time window to go on. I wrote down the difference so someone else could judge the evidence."),
        ],
        "tools": ["Raspberry Pi 5", "Ubuntu", "Windows 11", "VirtualBox", "Linux audit", "Wazuh", "Suricata"],
        "links": [("Read the endpoint report", LAB_REPORT), ("Open the full lab notebook", LAB_BOOK), ("Read the network investigation", LAB_NETWORK)],
    },
    "rarest": {
        "name": "RAREST FASHION", "route": "/projects/rarest", "kind": "Storefront & fulfillment", "status": "Public storefront",
        "summary": "I built a friend’s streetwear store around the size a shopper can actually buy and the order the owner has to fulfill.",
        "intro": "A friend needed an online home for his streetwear brand. The question that shaped the store was simple. If there’s one size left, what should the next shopper see?",
        "sections": [
            ("Where I started", "A tracksuit can be available in burgundy and sold out in someone’s size. The owner also needed to see what had been ordered and how it was getting to the customer."),
            ("What I built", "I connected each colorway and size to inventory, built a bag that remembers a shopper’s picks, and added guest checkout through Stripe. I also built RAE, a shopping assistant that can point someone to a colorway. On the owner’s side, I built views for stock, transactions, and fulfillment. A pickup order and a local drop-off need different information."),
            ("A decision worth keeping", "The page shows availability as someone shops. Before opening checkout, the server checks the chosen size again. When Stripe sends a payment notification, the store verifies it before updating the order."),
            ("Where it stands", "The storefront is public. You can open a product, see how the sizes are presented, and look through the collection. I maintain the store and the tools behind it for the owner."),
        ],
        "tools": ["JavaScript", "HTML & CSS", "Cloudflare Workers", "Cloudflare D1", "Stripe Checkout"],
        "links": [("See the burgundy set", RAREST+"/products/flare-set-burgundy"), ("Visit RAREST FASHION", RAREST+"/")],
    },
    "golden": {
        "name": "Golden Chyld Clothing", "route": "/projects/golden-chyld", "kind": "Storefront & art direction", "status": "Public storefront",
        "summary": "I built a campaign-led storefront for Jay Faded’s brand, with separate film edits for desktop and phone.",
        "intro": "Jay Faded’s campaign already had a look of its own. My job was to keep that feeling when someone went from watching the film to looking for a piece.",
        "sections": [
            ("The problem", "A wide shot can look great on a laptop and lose the garment when it’s cropped for a phone. The gallery also needed to work for somebody who just wanted to sit with one photograph."),
            ("What I made", "I cut eleven campaign shots into wide and vertical edits and paired each edit with a still. I built a gallery with keyboard controls and a separate path into the Summer Collection. The brand supplied the campaign material. I handled the edits and the storefront."),
            ("Under the surface", "I also built account controls for signing out across devices. I checked the flow with two sessions for one shopper and another account signed in separately. I wanted the first shopper’s sessions to end, their cart to stay, and the other person to carry on."),
            ("Where it stands", "The storefront is public. The gallery holds 49 photographs. On December 2, 2026, the Summer Collection showed four sold-out looks and offered release emails. People could still explore every look after the stock was gone."),
        ],
        "tools": ["HTML & CSS", "JavaScript", "Responsive video", "Cloudflare Workers", "Cloudflare D1"],
        "links": [("Open the campaign gallery", GOLDEN+"/galleries"), ("View the Summer Collection", GOLDEN+"/collections/summer"), ("Visit Golden Chyld", GOLDEN+"/")],
    },
}
SUPPORT = [
    ("IT Help Desk Ticketing", "I built a local Flask and SQLite workflow for assigning tickets, writing resolution notes, and tracking what happened.", "/projects/it-helpdesk-system"),
    ("Retail Demand Intelligence", "I compared forecasts on generated retail data and saved the predictions alongside the dashboard.", "/projects/retail-demand-intelligence"),
    ("SQL Business Analytics", "I wrote queries against a synthetic order dataset and checked that the totals reconciled.", "/projects/sql-business-analytics"),
]
EXPERIENCE = {
    "title": "Technical experience", "display": "At the workbench.",
    "intro": "The lab gives me time to experiment. At work there’s usually a person waiting for the machine, the printer, or the network to come back.",
    "roles":[
        ("GridWire PC LLC", "Computer and IT specialist", "Part-time, 2023–present", "I build and repair PCs and physical servers, diagnose hardware problems, and install Windows and Linux. The work also takes me out to small-business networks and printers. Before I hand something back, I want to see it do the thing the customer came in for."),
        ("Walsh University", "IT help desk technician", "2023–2024", "I helped students and staff connect devices, troubleshoot Wi-Fi and Ethernet, and work through support tickets. I learned to start with what the person saw, then work back through the device and the network."),
    ],
    "practice": "In GNS3 I can change a route and see what breaks. In Wireshark I can follow a DNS request and its reply. I use those tools alongside Linux and my home lab to practice the parts of troubleshooting I want to get better at.",
}
CREDENTIALS = {
    "title":"Certifications", "display":"What I’ve studied.",
    "intro":"These are the credentials behind my networking and security work. I’ve included the issuer records so you can check them yourself.",
    "primary":[
        ("CCNA", "Cisco", "November 2026", "Routing, switching, and IP connectivity gave me a way to narrow down where a connection fails.", "https://www.credly.com/badges/19af407d-ee73-41b1-9bc1-7a0b29c4dde6"),
        ("Security+", "CompTIA", "October 2026", "Access control and logging made more sense to me once I could follow a denied action through my own lab.", "https://www.credly.com/badges/c7609a17-35e1-4ce0-89ff-7ae3f4530cf2"),
        ("Six Sigma White Belt", "The Council for Six Sigma Certification", "November 2026", "I use the process-improvement basics when I write down a workflow and look for a missed step. Verification ID RYhbAEjf1B.", "https://www.sixsigmacouncil.org/six-sigma-certification-verification/"),
    ],
    "more":[
        ("Cyber Threat Intelligence 101", "arcX", "https://arcx.io/verify-certificate/822dae27b77546b3f59e332f9f328cadfc9ba483/2edfae3e2e1540d69a6a089a4079b2f0/copy/ftia"),
        ("Querying Data Certification", "The Career Accelerator", "https://www.credential.net/cd0e680e-5062-4715-9098-05580fdf324f"),
        ("Foundations of Cybersecurity", "Google", "https://coursera.org/verify/7H16W63BZN8D"),
        ("Connect and Protect: Networks and Network Security", "Google", "https://coursera.org/verify/JRYQ3T0X3DYV"),
        ("Cybersecurity Compliance Framework, Standards & Regulations", "IBM", "https://coursera.org/verify/LCO0A2YM5U23"),
        ("Object-Oriented Programming in Python", "Duke University", "https://coursera.org/verify/XNXRYD8RL7PI"),
        ("Play It Safe: Manage Security Risks", "Google", "https://www.coursera.org/account/accomplishments/records/JFTG7NXJ0KG6"),
    ],
    "honors":"At Walsh University, I earned Dean’s List recognition for five consecutive semesters, from spring 2024 through spring 2026, and joined Sigma Zeta.",
}
FUTURE = {
    "title":"The future", "display":"On my desk.",
    "intro":"I’m finishing my cybersecurity studies at Walsh, keeping SENTINEL-X running, and building something new with a partner. This is the part of the site I expect to change.",
    "sections":[
        ("Avercairn", "I’m working on software for home healthcare agencies. Right now I’m looking at who registers an agency and who gets to approve the people joining it."),
        ("The work I want to grow into", "I’d like my next role to put me close to a network or a security operations team. I want more practice tracing an issue with other people and explaining what I found when it’s my turn to hand it over."),
    ],
    "letter":"Dear future me, I hope you still have time to pick up the phone when the people you love call. I hope you remember the prayers you said when you had no idea how any of this would turn out. I’m curious where the work takes you. Ronny",
}
AVERCAIRN = {
    "title":"Avercairn", "display":"Avercairn Healthcare Technologies.",
    "intro":"I’m building software with a partner for skilled home healthcare agencies. The first thing I want to get right is what happens when a new agency joins.",
    "sections":[
        ("Why I’m working on it", "An agency brings in people with different jobs. The person approving staff access and the clinician doing a visit have different reasons to open the software. I want those differences to be clear from the first sign-in."),
        ("Where the build is today", "I’m working in a private AWS staging environment. The current work covers agency registration and administrator approval. Staging is where we can try that workflow, reset a test account, and change a decision while it’s still early."),
        ("What I want to verify next", "I want to take a fictional agency through signup, approve a second staff account, and check what each person can see. Then I can write a short build note that explains what passed and what still needs work."),
    ],
    "status":"Private AWS staging", "date":"December 2, 2026",
}
CONTACT = {
    "title":"Get in touch", "display":"Say hello.",
    "intro":"I’m open to early-career networking and security operations roles. If you work in either area, have a question about a project, or spotted something I missed in a lab note, I’d like to hear from you.",
    "short":"I’m open to networking and security operations roles. If a project brought you here, tell me which one. I’d be happy to talk through it.",
    "follow":"I use GitHub for work I can share publicly. LinkedIn is a good place to follow what I’m working on or send me a note.",
    "links":[("Email me",MAIL),("LinkedIn",LINKEDIN),("GitHub",GITHUB)],
}
