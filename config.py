# Job Finder Telegram Bot - Configuration

import os

# Database path
DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'jobs.db')

# Telegram Bot Token (get from @BotFather)
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# ============================================
# ALL JOB CATEGORIES IN LIFE (Comprehensive)
# ============================================

JOB_CATEGORIES = {
    # ================================
    # 1. TECHNOLOGY & PROGRAMMING
    # ================================
    "1": {
        "name": "💻 برمجة وتطوير",
        "arabic_name": "Technology & Programming",
        "keywords": [
            "software developer", "backend developer", "frontend developer", "full stack developer",
            "mobile developer", "android developer", "ios developer", "react developer",
            "python developer", "java developer", "javascript developer", "nodejs developer",
            "PHP developer", "Laravel developer", "wordpress developer", "web developer",
            "DevOps engineer", "cloud engineer", "AWS", "Azure", "docker", "kubernetes",
            "data engineer", "machine learning engineer", "AI engineer", "data scientist",
            "embedded systems", "game developer", "unity developer", "unreal engine",
            "software architect", "technical lead", "CTO", "mobile apps", "apps developer",
            " مبرمج ", "مطور", "برمجة", "كمبيوتر", "IT", "حاسوب", "Software Engineer",
            "Database Administrator", "QA Engineer", "Tester", "Scrum Master", "Product Manager",
            "UI Engineer", "API Developer", "Backend", "Frontend", "Full Stack",
            ".NET developer", "C# developer", "golang developer", "rust developer", "swift developer"
        ]
    },
    
    "2": {
        "name": "🎨 تصميم و إبداع",
        "arabic_name": "Design & Creative",
        "keywords": [
            "graphic designer", "UI designer", "UX designer", "UI/UX designer",
            "motion designer", "motion graphics", "animator", "2D animator", "3D animator",
            "illustrator", "character designer", "storyboard artist",
            "web designer", "landing page designer", "figma designer", "sketch designer",
            "photoshop", "illustrator", "after effects", "indesign",
            "creative director", "art director", "visual designer", "brand designer",
            "logo designer", "identity designer", "packaging designer",
            "UX researcher", "UX writer", "content strategist",
            "مصمم", "تصميم", "جرافيك", "فوتوشوب", "إبداع", "أدوبي", "creative",
            "Product Designer", "Interaction Designer", "Design Lead", "Artwork", "Infographic"
        ]
    },
    
    "3": {
        "name": "🎬 فيديو ووسائط",
        "arabic_name": "Video & Media",
        "keywords": [
            "video editor", "video production", "film editor", "cinematographer",
            "director", "filmmaker", "camera operator", "photographer", "photo editor",
            "colorist", "sound designer", "audio engineer", "music producer",
            "podcast producer", "content creator", "YouTuber", "influencer",
            "social media creator", "reels creator", "short video", "TikTok creator",
            " مونتير ", "فيديو", "تصوير", "مونتاج", "صوت", "إنتاج", "producer",
            "Broadcast", "Live Streaming", "Streaming", "Premiere Pro", "DaVinci Resolve"
        ]
    },
    
    # ================================
    # 2. BUSINESS & ADMINISTRATION
    # ================================
    "4": {
        "name": "📊 تسويق رقمي",
        "arabic_name": "Digital Marketing",
        "keywords": [
            "digital marketing", "marketing manager", "social media manager",
            "SEO specialist", "SEO expert", "content marketing", "email marketing",
            "PPC specialist", "Google Ads", "Facebook Ads", "Meta Ads Manager",
            "influencer marketing", "affiliate marketing", "growth hacking",
            "marketing coordinator", "brand manager", "marketing strategist",
            "CMO", "chief marketing officer", "marketing director",
            "حملات", "إعلانات", "فيسبوك", "جوجل", "سوشيال ميديا", "تسويق",
            "Google Analytics", "Marketing Automation", "CRM Marketing", "Lead Generation"
        ]
    },
    
    "5": {
        "name": "📈 مبيعات وخدمةعملاء",
        "arabic_name": "Sales & Customer Service",
        "keywords": [
            "sales manager", "sales representative", "sales executive", "account manager",
            "business development", "BDC", "customer service", "customer support",
            "call center", "telesales", "telemarketing", "sales coordinator",
            "real estate sales", "car sales", "insurance sales",
            "مبيعات", "مبيعات", "كول سنتر", "خدمة عملاء", "مسوق", "مندوب مبيعات",
            "Sales Director", "Sales Engineer", "Account Executive", "Client Success",
            "Technical Sales", "Inside Sales", "Outside Sales", "B2B Sales", "B2C Sales"
        ]
    },
    
    "6": {
        "name": "📝 كتابة ومحتوى",
        "arabic_name": "Writing & Content",
        "keywords": [
            "content writer", "copywriter", "technical writer", "content editor",
            "blog writer", "SEO writer", "article writer", "journalist",
            "editor", "proofreader", "translator", "localization specialist",
            "Arabic content", "English content", "freelance writer",
            "scriptwriter", "screenwriter", "dialogue writer",
            "كاتب", "محتوى", "محرر", "كاتب محتوى", "مراسل", "صحفي", "translator",
            "Proofreading", "Localization", "Copywriting", "Script Writing"
        ]
    },
    
    "7": {
        "name": "🌐 إدارة مواقع",
        "arabic_name": "Web & IT Administration",
        "keywords": [
            "network administrator", "system administrator", "IT support",
            "help desk", "IT technician", "hardware technician",
            "webmaster", "site administrator", "server admin",
            "Linux admin", "Windows admin", "IT manager", "IT director",
            "أمن معلومات", "Cybersecurity", "Penetration tester", "Security analyst",
            "IT", "شبكات", "دعم فني", "مسؤول نظام", "admin", "server",
            "Database Admin", "DBA", "Cloud Architect", "Solutions Architect"
        ]
    },
    
    # ================================
    # 3. FINANCE & BUSINESS
    # ================================
    "8": {
        "name": "💰 محاسبة ومالية",
        "arabic_name": "Accounting & Finance",
        "keywords": [
            "accountant", "senior accountant", "accountant manager", "cost accountant",
            "financial analyst", "financial manager", "finance manager",
            "budgeting", "auditor", "internal auditor", "external auditor",
            "tax accountant", "tax consultant", "bookkeeper", "payroll specialist",
            "CFO", "Chief Financial Officer", "Finance Director",
            "محاسب", "مالية", "محاسبة", "ضريبة", "ميزانية", "تدقيق", "banking",
            "Banking", "Investment Banking", "Treasury", "Risk Management",
            "Actuarial", "Compliance", "Financial Controller"
        ]
    },
    
    "9": {
        "name": "📋 إدارة أعمال",
        "arabic_name": "Business Administration",
        "keywords": [
            "business analyst", "business manager", "operations manager",
            "project manager", "PMO", "program manager", "scrum master",
            "agile coach", "change manager", "process improvement",
            "product manager", "product owner", "business development manager",
            "CEO", "COO", "Managing Director", "General Manager",
            "إدارة", "مدير", "تحليل أعمال", "إدارة مشاريع", "pm", "مدير مشاريع",
            "Strategy", "Consultant", "Management Consultant", "Business Coach",
            "Process Engineer", "Operations Director", "Supply Chain"
        ]
    },
    
    # ================================
    # 4. ENGINEERING
    # ================================
    "10": {
        "name": "🏗️ هندسة مدنية",
        "arabic_name": "Civil Engineering",
        "keywords": [
            "civil engineer", "structural engineer", "site engineer", "site manager",
            "construction manager", "project engineer", "architect",
            "architectural engineer", "MEP engineer", "electrical engineer",
            "mechanical engineer", "plumbing engineer", "HVAC engineer",
            "quantity surveyor", "cost engineer", "estimation engineer",
            "مهندس مدني", "مهندس إنشائي", "مهندس معمار", "مهندس موقع",
            "construction", "building", "infrastructure", "urban planning",
            "Surveyor", "Site Supervisor", "Project Coordinator", "BIM Engineer",
            "Landscape Architect", "Interior Designer", "Urban Planner"
        ]
    },
    
    "11": {
        "name": "⚡ هندسة كهرباء وإلكترونيات",
        "arabic_name": "Electrical & Electronics Engineering",
        "keywords": [
            "electrical engineer", "electronics engineer", "hardware engineer",
            "embedded engineer", "PCB designer", "circuit designer",
            "power engineer", "telecom engineer", "network engineer",
            "control engineer", "automation engineer", "PLC programmer",
            "SCADA engineer", "instrumentation engineer",
            "مهندس كهرباء", "مهندس إلكترونيات", "مهندس تحكم", "automation",
            "Power Systems", "Renewable Energy", "Solar Engineer", "Wind Engineer",
            "Semiconductor", "VLSI", "FPGA", "RF Engineer", "Telemetry"
        ]
    },
    
    "12": {
        "name": "🔧 هندسة ميكانيكية",
        "arabic_name": "Mechanical Engineering",
        "keywords": [
            "mechanical engineer", "design engineer", "production engineer",
            "manufacturing engineer", "process engineer", "quality engineer",
            "automotive engineer", "aerospace engineer", "CAD engineer",
            "tool engineer", "die design", "mold design", "R&D engineer",
            "fluid mechanics", "thermal engineer", "HVAC engineer",
            "مهندس ميكانيكا", "مهندس إنتاج", "مهندس تصنيع", "design",
            "Finite Element Analysis", "CFD", "CAD/CAM", "CNC Programmer",
            "Robotics Engineer", "Maintenance Engineer", "Piping Engineer"
        ]
    },
    
    # ================================
    # 5. HEALTHCARE & MEDICAL
    # ================================
    "13": {
        "name": "🏥 طب وصحة",
        "arabic_name": "Medical & Healthcare",
        "keywords": [
            "doctor", "physician", "surgeon", "dentist", "pharmacist",
            "nurse", "medical assistant", "physiotherapist", "lab technician",
            "radiologist", "ultrasound technician", "MRI technician",
            "medical representative", "medical sales", "healthcare manager",
            "دكتور", "طبيب", "صيدلي", "تمريض", "ممرض", "فني معمل", "علاج طبيعي",
            "Veterinarian", "Pet Care", "Medical Secretary", "Hospital Administrator"
        ]
    },
    
    "14": {
        "name": "💊 صناعة دوائية",
        "arabic_name": "Pharmaceutical Industry",
        "keywords": [
            "pharmacist", "pharmaceutical engineer", "QA pharma", "QC pharma",
            "drug safety", "clinical research", "clinical trial", "CRA",
            "regulatory affairs", "medical affairs", "medical advisor",
            "pharma sales", "pharma marketing", "chemist", "lab analyst",
            "صيدلة", "دواء", "كيمياء", "تجارب سريرية", "بحاث", "مراقب جودة",
            "Formulation Scientist", "Biotechnology", "Regulatory Writer"
        ]
    },
    
    # ================================
    # 6. EDUCATION & TRAINING
    # ================================
    "15": {
        "name": "🎓 تعليم وتدريب",
        "arabic_name": "Education & Training",
        "keywords": [
            "teacher", "math teacher", "science teacher", "english teacher",
            "arabic teacher", "physics teacher", "chemistry teacher",
            "school principal", "educational supervisor", "curriculum developer",
            "trainer", "corporate trainer", "instructor", "lecturer",
            "professor", "university professor", "teaching assistant",
            "معلم", "أستاذ", "مدرب", "مدرس", "تعليم", "تدريب", "محاضر",
            "ESL Teacher", "Online Teacher", "Tutor", "Academic Advisor",
            "Education Manager", "Learning Developer", "Instructional Designer"
        ]
    },
    
    "16": {
        "name": "📚 بحث علمي",
        "arabic_name": "Scientific Research",
        "keywords": [
            "researcher", "research scientist", "lab researcher", "data analyst",
            "statistician", "biologist", "chemist", "physicist",
            "research assistant", "PhD student", "postdoc", "fellow",
            "academic writer", "grant writer", "scientific writer",
            "باحث", "عالم", "بحث", "عالم أبحاث", "إحصائي", "bioinformatics",
            "Research Coordinator", "Principal Investigator", "Lab Manager"
        ]
    },
    
    # ================================
    # 7. LAW & LEGAL
    # ================================
    "17": {
        "name": "⚖️ قانون وحقوق",
        "arabic_name": "Law & Legal",
        "keywords": [
            "lawyer", "attorney", "legal counsel", "legal consultant",
            "corporate lawyer", "criminal lawyer", "civil lawyer",
            "notary", "legal assistant", "paralegal", "legal secretary",
            "judge", "arbitrator", "mediator", "legal translator",
            "محامي", "قانون", "حقوق", "قضاء", "تحكيم", "موثق", "مرافعة",
            "Compliance Officer", "Legal Officer", "Contract Manager",
            "IP Lawyer", "Tax Lawyer", "Corporate Secretary"
        ]
    },
    
    # ================================
    # 8. HOSPITALITY & SERVICES
    # ================================
    "18": {
        "name": "🏨 ضيافة وسياحة",
        "arabic_name": "Hospitality & Tourism",
        "keywords": [
            "hotel manager", "front desk", "receptionist", "concierge",
            "housekeeping", "food & beverage", "restaurant manager",
            "chef", "cook", "waiter", "barista", "bartender",
            "tour guide", "travel agent", "travel consultant",
            "event planner", "wedding planner", "catering manager",
            "فندق", "مطعم", "سياحة", "ضيافة", "استقبال", "مطبخ", "travel",
            "Cruise Staff", "Airline", "Airport", "Hotel Receptionist"
        ]
    },
    
    "19": {
        "name": "🚗 نقل ولوجستيات",
        "arabic_name": "Transportation & Logistics",
        "keywords": [
            "logistics manager", "supply chain manager", "warehouse manager",
            "fleet manager", "driver", "delivery driver", "courier",
            "dispatcher", "shipping coordinator", "import/export coordinator",
            "customs broker", "freight forwarder", "cargo agent",
            "لوجستيات", "شحن", "نقل", "مخازن", "سائق", "توصيل", "supply chain",
            "Inventory Manager", "Procurement", "Purchasing", "Supply Analyst"
        ]
    },
    
    # ================================
    # 9. MEDIA & ENTERTAINMENT
    # ================================
    "20": {
        "name": "🎙️ إعلام وإذاعة",
        "arabic_name": "Media & Broadcasting",
        "keywords": [
            "journalist", "news anchor", "reporter", "correspondent",
            "producer", "broadcasting", "TV presenter", "radio presenter",
            "media planner", "PR specialist", "press secretary",
            "communications manager", "public relations", "brand communications",
            "صحفي", "مذيع", "مراسل", "إعلام", "Relations Public", "PR Manager",
            "Communications", "Media Relations", "Press Officer", "Corporate Communications"
        ]
    },
    
    "21": {
        "name": "🎮 ألعاب وترفيه",
        "arabic_name": "Gaming & Entertainment",
        "keywords": [
            "game developer", "game designer", "game artist", "game animator",
            "QA tester games", "level designer", "game producer",
            "esports manager", "game streaming", "Twitch streamer",
            "content creator", "live streamer", "YouTube gaming",
            "ألعاب", "جيمينج", "إسبورتس", "streaming", "game development",
            "Game Writer", "Narrative Designer", "Technical Artist", "VFX Artist"
        ]
    },
    
    # ================================
    # 10. AGRICULTURE & ENVIRONMENT
    # ================================
    "22": {
        "name": "🌾 زراعة وطعام",
        "arabic_name": "Agriculture & Food",
        "keywords": [
            "agricultural engineer", "agronomist", "farmer", "agriculture manager",
            "food engineer", "food scientist", "food technologist",
            "quality control food", "QA food", "nutritionist",
            "chef", "pastry chef", "baker", "food photographer",
            "زراعة", "طعام", "غذاء", "إنتاج غذائي", "Quality Assurance Food",
            "Food Safety", "Supply Chain Food", "Dairy", " Poultry", "Farming"
        ]
    },
    
    "23": {
        "name": "🌍 بيئة وطاقة",
        "arabic_name": "Environment & Energy",
        "keywords": [
            "environmental engineer", "sustainability engineer", "energy engineer",
            "solar engineer", "wind engineer", "renewable energy",
            "waste management", "water treatment", "pollution control",
            "environmental consultant", "ESG analyst", "climate specialist",
            "بيئة", "طاقة متجددة", "شمسية", "رياح", "طاقة", "climate change",
            "Carbon Footprint", "Green Building", "Sustainability Analyst"
        ]
    },
    
    # ================================
    # 11. SECURITY & SAFETY
    # ================================
    "24": {
        "name": "🛡️ أمن وسلامة",
        "arabic_name": "Security & Safety",
        "keywords": [
            "security guard", "security manager", "safety engineer",
            "health and safety", "HSE manager", "HSE officer",
            "fire safety", "firefighter", "lifeguard", "security officer",
            "cyber security", "information security", "ethical hacker",
            "SOC analyst", "CISO", "security consultant",
            "أمن", "حماية", "سلامة", "أمن سيبراني", "fire safety", "HSE",
            "Loss Prevention", "Risk Assessment", "CCTV", "Access Control"
        ]
    },
    
    # ================================
    # 12. SPORTS & FITNESS
    # ================================
    "25": {
        "name": "🏋️ رياضة ولياقة",
        "arabic_name": "Sports & Fitness",
        "keywords": [
            "fitness trainer", "gym instructor", "personal trainer",
            "yoga instructor", "pilates instructor", "sports coach",
            "football coach", "basketball coach", "swimming instructor",
            "physiotherapist", "sports therapist", "nutritionist fitness",
            "sports manager", "talent scout", "sports commentator",
            "مدرب رياضي", "لياقة", "جيم", "coach", "trainer", "رياضة",
            "Sports Agent", "Event Coordinator Sports", "Sports Marketing"
        ]
    },
    
    # ================================
    # 13. REAL ESTATE & CONSTRUCTION
    # ================================
    "26": {
        "name": "🏠 عقارات وبناء",
        "arabic_name": "Real Estate & Construction",
        "keywords": [
            "real estate agent", "real estate sales", "property consultant",
            "property manager", "real estate developer", "broker",
            "appraiser", "valuation", "land surveyor",
            "interior designer", "interior architect", "space planner",
            "project developer", "facility manager", "building inspector",
            "عقارات", " продаж недвижимости", "مكتب عقاري", "وسيط عقاري", "brokerage",
            "Commercial Agent", "Residential Sales", "Property Developer"
        ]
    },
    
    # ================================
    # 14. GOVERNMENT & PUBLIC SECTOR
    # ================================
    "27": {
        "name": "🏛️ حكومي وخدماتي",
        "arabic_name": "Government & Public Service",
        "keywords": [
            "government jobs", "public sector", "civil service",
            "municipal", "customs officer", "immigration officer",
            "police officer", "army officer", "firefighter public",
            "embassy", "consulate", "diplomat", "foreign affairs",
            "public administration", "policy analyst", "government relations",
            "حكومي", "رسمي", "خدماتي", "جهاز الدولة", "وزاري",
            "Public Policy", "NGO", "Charity", "Human Rights", "Social Work"
        ]
    },
    
    # ================================
    # 15. SKILLED TRADES
    # ================================
    "28": {
        "name": "🔨 حرف ومهنية",
        "arabic_name": "Skilled Trades",
        "keywords": [
            "electrician", "plumber", "carpenter", "mason", "bricklayer",
            "welder", "machinist", "metal worker", "painter", "decorator",
            "AC technician", "refrigeration technician", "lift technician",
            "car mechanic", "diesel mechanic", "aviation mechanic",
            "فني", "حرفي", "كهربائي", "سباك", "نجار", "حداد", "فني تكييف",
            "CNC Operator", "Tool Maker", "Jeweler", "Tailor", "Cutter"
        ]
    },
    
    # ================================
    # 16. ADMINISTRATIVE & SECRETARIAL
    # ================================
    "29": {
        "name": "📋 مكتبية وسكرتارية",
        "arabic_name": "Administrative & Secretarial",
        "keywords": [
            "secretary", "executive secretary", "personal assistant", "PA",
            "office manager", "receptionist", "data entry", "typist",
            "administrative assistant", "office administrator", "clerk",
            "copier operator", "mail clerk", "record keeper",
            "سكرتير", "مساعد إداري", "موظف استقبال", "موظف مكتب", "data entry",
            "Executive Assistant", "Virtual Assistant", "Front Office", "Office Coordinator"
        ]
    },
    
    # ================================
    # 17. HUMAN RESOURCES
    # ================================
    "30": {
        "name": "👥 موارد بشرية",
        "arabic_name": "Human Resources",
        "keywords": [
            "HR manager", "human resources manager", "HR specialist",
            "recruiter", "recruitment", "talent acquisition",
            "payroll specialist", "compensation analyst", "benefits administrator",
            "training coordinator", "HR coordinator", "personnel officer",
            "employee relations", "labor relations", "HRIS",
            "موارد بشرية", "HR", "توظيف", "تنظيم", "تطوير", "شؤون موظفين",
            "HR Director", "HR Business Partner", "Learning & Development"
        ]
    },
    
    # ================================
    # 18. TELECOMMUNICATIONS
    # ================================
    "31": {
        "name": "📡 اتصالات وتكنولوجيا",
        "arabic_name": "Telecommunications",
        "keywords": [
            "telecom engineer", "network engineer", "system engineer",
            "IT support", "help desk", "technical support",
            "VoIP engineer", "telecom technician", "field engineer",
            "installation technician", "fiber optic", "cabling technician",
            "wireless engineer", "RF engineer", "microwave engineer",
            "اتصالات", "شبكات", "تليكوم", "فني اتصالات", "installation",
            "Telecom Sales", "Account Manager Telecom", "BSS Engineer", "OSS Engineer"
        ]
    },
    
    # ================================
    # 19. DATA & ANALYTICS
    # ================================
    "32": {
        "name": "📊 تحليل بيانات",
        "arabic_name": "Data & Analytics",
        "keywords": [
            "data analyst", "data scientist", "business analyst",
            "BI analyst", "Tableau developer", "Power BI developer",
            "SQL developer", "database developer", "data engineer",
            "data architect", "machine learning", "AI specialist",
            "big data", "hadoop", "spark", "data visualization",
            "محلل بيانات", "بيانات", "تحليل", "BI", "business intelligence",
            "Analytics Manager", "Data Warehouse", "ETL Developer", "Data Governance"
        ]
    },
    
    # ================================
    # 20. RETAIL & MERCHANDISING
    # ================================
    "33": {
        "name": "🛒 تجزئة ومبيعات",
        "arabic_name": "Retail & Merchandising",
        "keywords": [
            "retail manager", "store manager", "branch manager",
            "merchandiser", "visual merchandising", "retail supervisor",
            "cashier", "sales associate", "store clerk", "buyer",
            "purchasing manager", "inventory manager", "stock controller",
            "تجزئة", "متجر", "مبيعات التجزئة", "buyer", "vending",
            "Retail Director", "Category Manager", "Store Operations", "Shop Manager"
        ]
    },
    
    # ================================
    # 21. NON-PROFIT & CHARITY
    # ================================
    "34": {
        "name": "❤️ خيريات ومنظمات",
        "arabic_name": "Non-Profit & Charity",
        "keywords": [
            "NGO", "non-profit", "charity", "volunteer coordinator",
            "fundraising manager", "grants manager", "donor relations",
            "program coordinator", "social worker", "community manager",
            "advocacy", "human rights", "development officer",
            "منظمات غير هادفة للربح", "جمعيات خيرية", "تطوع", "تنموية",
            "Program Manager NGO", "Grant Writer", "Impact Assessment", "Social Enterprise"
        ]
    },
    
    # ================================
    # 22. STARTUPS & ENTREPRENEURSHIP
    # ================================
    "35": {
        "name": "🚀 ريادة وأعمال",
        "arabic_name": "Startups & Entrepreneurship",
        "keywords": [
            "founder", "co-founder", "CEO startup", "CTO startup",
            "product manager", "growth hacker", "business development",
            "sales startup", "marketing startup", "operations startup",
            "investor relations", "venture capital", "angel investor",
            "startup founder", "entrepreneur", "business owner",
            "مؤسس", "ريادة", "ريادي", "مشروع", "فكرة", "استثمار", "angel",
            "Pitch Deck", "Business Plan", "Incubator", "Accelerator", "Co-founder"
        ]
    },
    
    # ================================
    # 23. MARITIME & AVIATION
    # ================================
    "36": {
        "name": "✈️ طيران وبحرية",
        "arabic_name": "Aviation & Maritime",
        "keywords": [
            "pilot", "flight attendant", "air traffic controller",
            "airport manager", "airline manager", "aviation safety",
            "aircraft engineer", "mechanic aircraft", "dispatcher aviation",
            "maritime", "nautical", "captain", "first mate", "deck officer",
            "port manager", "shipping", "cargo", "logistics maritime",
            "طيار", "طيران", "ملاحة", "سفن", "موانئ", "captain", "vessel",
            "Airport Operations", "Ground Staff", "Cabin Crew", "Marine Engineer"
        ]
    },
    
    # ================================
    # 24. FASHION & BEAUTY
    # ================================
    "37": {
        "name": "👗 أزياء وجمال",
        "arabic_name": "Fashion & Beauty",
        "keywords": [
            "fashion designer", "fashion buyer", "merchandiser fashion",
            "stylist", "personal stylist", "fashion consultant",
            "makeup artist", "hairstylist", "beautician", "nail technician",
            "cosmetologist", "skin care", "beauty advisor", "SPA therapist",
            "أزياء", "جمال", "مكياج", "شعر", "تصميم أزياء", "stylist",
            "Fashion Photographer", "Wardrobe Stylist", "Visual Merchandiser", "Fashion Editor"
        ]
    },
    
    # ================================
    # 25. SCIENTIFIC & LABORATORY
    # ================================
    "38": {
        "name": "🔬 علوم ومختبرات",
        "arabic_name": "Science & Laboratory",
        "keywords": [
            "lab technician", "lab manager", "research scientist",
            "chemist", "biologist", "microbiologist", "pharmacist lab",
            "quality control", "QC technician", "QA chemist",
            "spectroscopy", "chromatography", "analytical chemist",
            "مختبر", "كيمياء", "أحياء", "ميكروبيولوجي", "تحليل", "lab work",
            "Lab Director", "QC Manager", "Quality Assurance Lab", "R&D Scientist"
        ]
    },
    
    # ================================
    # 26. RELIGIOUS & SPIRITUAL
    # ================================
    "39": {
        "name": "🕌 ديني وأوقاف",
        "arabic_name": "Religious & Endowment",
        "keywords": [
            "imam", "sheikh", "preacher", "religious teacher",
            "Quran teacher", "Islamic studies", "religious researcher",
            "mosque manager", "waqf administrator", "charity manager",
            "religious advisor", "fatwa issuer", "Islamic finance",
            "إمام", "شيخ", "ديني", "مسجد", "أوقاف", "فقه", "Islamic",
            "Religious Counselor", "Spiritual Guide", "Waqf Manager"
        ]
    },
    
    # ================================
    # 27. EMERGENCY & RESCUE
    # ================================
    "40": {
        "name": "🚨 طوارئ وإسعافات",
        "arabic_name": "Emergency & Rescue",
        "keywords": [
            "paramedic", "EMT", "emergency medical technician",
            "ambulance driver", "emergency doctor", "ER physician",
            "disaster management", "relief coordinator", "search rescue",
            "firefighter", "fire chief", "safety officer emergency",
            "crisis manager", "emergency coordinator", "first aid instructor",
            "طوارئ", "إسعاف", "إنقاذ", "طب طوارئ", "عناية مركزة", "ambulance",
            "Emergency Manager", "Disaster Response", "Crisis Management", "911 Operator"
        ]
    }
}


# ============================================
# JOB SOURCES / WEBSITES (All Platforms)
# ============================================

JOB_SOURCES = [
    # ===== EGYPT =====
    {
        "name": "Wuzzuf",
        "url": "https://www.wuzzuf.net",
        "country": "Egypt",
        "language": "Arabic + English",
        "api_available": False,
        "scraping_difficulty": "Medium"
    },
    {
        "name": "Forasna",
        "url": "https://www.forasna.com",
        "country": "Egypt",
        "language": "Arabic",
        "api_available": False,
        "scraping_difficulty": "Medium"
    },
    {
        "name": "Jobzella",
        "url": "https://jobzella.com",
        "country": "Egypt",
        "language": "English",
        "api_available": False,
        "scraping_difficulty": "Medium"
    },
    {
        "name": "Glassdoor Egypt",
        "url": "https://www.glassdoor.com",
        "country": "Global",
        "language": "English",
        "api_available": True,
        "scraping_difficulty": "Hard (requires login)"
    },
    
    # ===== ARAB GULF =====
    {
        "name": "GulfTalent",
        "url": "https://www.gulf-talent.com",
        "country": "Gulf",
        "language": "English",
        "api_available": False,
        "scraping_difficulty": "Medium"
    },
    {
        "name": "GulfJobs",
        "url": "https://www.gulfjobs.com",
        "country": "Gulf",
        "language": "English",
        "api_available": False,
        "scraping_difficulty": "Medium"
    },
    {
        "name": "Dubizzle",
        "url": "https://www.dubizzle.com",
        "country": "UAE",
        "language": "English",
        "api_available": False,
        "scraping_difficulty": "Medium"
    },
    {
        "name": "Bayt",
        "url": "https://www.bayt.com",
        "country": "Middle East",
        "language": "English + Arabic",
        "api_available": True,
        "scraping_difficulty": "Medium"
    },
    
    # ===== SAUDI ARABIA =====
    {
        "name": "GulfTalent Saudi",
        "url": "https://www.gulf-talent.com/countries/saudi-arabia/",
        "country": "Saudi Arabia",
        "language": "English",
        "api_available": False,
        "scraping_difficulty": "Medium"
    },
    {
        "name": "Saudi Jobs",
        "url": "https://www.saudijobs.net",
        "country": "Saudi Arabia",
        "language": "English + Arabic",
        "api_available": False,
        "scraping_difficulty": "Medium"
    },
    
    # ===== GLOBAL =====
    {
        "name": "LinkedIn Jobs",
        "url": "https://www.linkedin.com/jobs",
        "country": "Global",
        "language": "English",
        "api_available": True (Premium),
        "scraping_difficulty": "Very Hard (anti-bot)"
    },
    {
        "name": "Indeed",
        "url": "https://www.indeed.com",
        "country": "Global",
        "language": "English",
        "api_available": True,
        "scraping_difficulty": "Medium"
    },
    {
        "name": "Glassdoor",
        "url": "https://www.glassdoor.com",
        "country": "Global",
        "language": "English",
        "api_available": True,
        "scraping_difficulty": "Hard"
    },
    {
        "name": "RemoteOK",
        "url": "https://remoteok.com",
        "country": "Remote/Global",
        "language": "English",
        "api_available": False,
        "scraping_difficulty": "Easy"
    },
    {
        "name": "We Work Remotely",
        "url": "https://weworkremotely.com",
        "country": "Remote/Global",
        "language": "English",
        "api_available": False,
        "scraping_difficulty": "Easy"
    },
    
    # ===== FREELANCE =====
    {
        "name": "Freelancer",
        "url": "https://www.freelancer.com",
        "country": "Global",
        "language": "English",
        "api_available": True,
        "scraping_difficulty": "Hard"
    },
    {
        "name": "Upwork",
        "url": "https://www.upwork.com",
        "country": "Global",
        "language": "English",
        "api_available": True,
        "scraping_difficulty": "Hard"
    },
    {
        "name": "Mostaql",
        "url": "https://mostaql.com",
        "country": "Arab World",
        "language": "Arabic",
        "api_available": True,
        "scraping_difficulty": "Easy"
    },
    {
        "name": "Khamsat",
        "url": "https://khamsat.com",
        "country": "Arab World",
        "language": "Arabic",
        "api_available": True,
        "scraping_difficulty": "Easy"
    },
    
    # ===== AGGREGATORS =====
    {
        "name": "Jooble",
        "url": "https://jooble.org",
        "country": "Global",
        "language": "English",
        "api_available": True,
        "scraping_difficulty": "Easy"
    },
    {
        "name": "CareerJet",
        "url": "https://www.careerjet.com",
        "country": "Global",
        "language": "English",
        "api_available": True,
        "scraping_difficulty": "Easy"
    },
    {
        "name": "ZipRecruiter",
        "url": "https://www.ziprecruiter.com",
        "country": "USA",
        "language": "English",
        "api_available": True,
        "scraping_difficulty": "Medium"
    }
]


# ============================================
# NOTIFICATION SETTINGS
# ============================================

NOTIFICATION_TIME = "09:00"  # Time to send daily jobs (24-hour format)
MAX_JOBS_PER_NOTIFICATION = 15

# How often to check for new jobs
SCRAPING_INTERVAL_HOURS = 6

# How many days before job is considered old
JOB_EXPIRY_DAYS = 30

# ============================================
# SCRAPING SETTINGS
# ============================================

# Number of jobs to scrape per source per category
MAX_JOBS_PER_SOURCE = 50

# Delay between requests (seconds) - be respectful!
REQUEST_DELAY = 2

# User agents rotation
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15"
]