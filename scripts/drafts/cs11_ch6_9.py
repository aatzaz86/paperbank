# Class 11 Computer Science & Entrepreneurship (PECTAA 2025) - draft questions, units 6-9.
# Removals avoided: 6.4-6.5 blockchain; 7.3 digital divide; 9.5 financial concepts. Deleted exercise questions not used.
# Page = printed page number (PDF page - 3).

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind=None):
    d = dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
    if kind: d["kind"] = kind
    return d

MCQ = [
 # ---- Unit 6: Emerging Technologies
 M(6, "6.1", 87, "easy", "New technologies that are developing and expected to change how we live and work are called:", ["legacy technologies", "emerging technologies", "obsolete technologies", "manual systems"], 1, "E.g. cloud, AI, edge computing."),
 M(6, "6.2", 88, "easy", "Delivering computing services such as storage and servers over the internet is:", ["cloud computing", "edge computing", "parallel computing", "batch processing"], 0, "Pay as you use."),
 M(6, "6.2", 88, "medium", "Creating several virtual machines on one physical server is called:", ["virtualization", "elasticity", "deployment", "encryption"], 0, "Basis of cloud."),
 M(6, "6.2", 88, "medium", "Automatically adding or removing resources as demand changes is:", ["virtualization", "elasticity", "on-demand access", "multi-cloud"], 1, "Elasticity."),
 M(6, "6.2", 89, "medium", "Renting virtual servers, storage and networks from a provider is:", ["SaaS", "PaaS", "IaaS", "FaaS"], 2, "Infrastructure as a Service."),
 M(6, "6.2", 89, "medium", "Google App Engine, which gives developers a platform to build and run apps, is an example of:", ["IaaS", "PaaS", "SaaS", "private cloud"], 1, "Platform as a Service."),
 M(6, "6.2", 89, "easy", "Gmail and Google Docs used through a browser are examples of:", ["IaaS", "PaaS", "SaaS", "hybrid cloud"], 2, "Software as a Service."),
 M(6, "6.2", 90, "easy", "A cloud deployment model combining public and private cloud features is:", ["public cloud", "hybrid cloud", "community cloud", "multi-cloud"], 1, "Model paper MCQ."),
 M(6, "6.2", 90, "medium", "Using services of more than one cloud provider is called:", ["hybrid cloud", "multi-cloud", "private cloud", "edge cloud"], 1, "Avoids depending on one vendor."),
 M(6, "6.2", 90, "medium", "A cloud used by only one organization is a:", ["public cloud", "private cloud", "multi-cloud", "community cloud"], 1, "More control and security."),
 M(6, "6.3", 91, "easy", "Saving photos on Google Drive is an application of cloud computing in:", ["data storage", "web hosting", "edge computing", "robotics"], 0, "Cloud storage."),
 M(6, "6.3", 92, "medium", "Laws about where and how data must be stored relate to which implication of cloud computing?", ["cost", "compliance and regulatory issues", "scalability", "virtualization"], 1, "Data protection laws."),
 M(6, "6.6", 98, "medium", "Processing data close to where it is produced, instead of in a distant cloud, is:", ["edge computing", "serverless computing", "virtualization", "SaaS"], 0, "Reduces delay."),
 M(6, "6.6", 98, "medium", "In serverless architecture, developers:", ["buy and manage servers", "write code while the provider manages servers", "do not need the internet", "use only private clouds"], 1, "Pay per execution."),
 M(6, "6.6", 98, "medium", "Edge computing is very useful for autonomous vehicles because it:", ["increases delay", "gives fast real-time decisions", "needs more cables", "stores data only in cloud"], 1, "Low latency."),
 # ---- Unit 7: Legal and Ethical Aspects (7.3 removed)
 M(7, "7.1", 101, "easy", "Legal agreements that explain how a service may be used are called:", ["terms of use", "privacy virus", "cookies", "patents"], 0, "Also terms of service."),
 M(7, "7.1", 102, "medium", "A clause that limits the provider's responsibility if the service goes down is:", ["user obligations", "limitation of liability", "termination", "privacy"], 1, "Limitation of liability."),
 M(7, "7.1", 103, "medium", "A clause allowing Facebook to suspend accounts that violate rules is:", ["termination of service", "privacy and data use", "intellectual property", "limitation of liability"], 0, "Termination clause."),
 M(7, "7.1", 103, "medium", "Using software without a licence may result in legal action for:", ["phishing", "software piracy", "spam", "pharming"], 1, "Legal ramifications."),
 M(7, "7.2", 104, "easy", "Unwanted messages received on email or phone are called:", ["spyware", "spam", "cookies", "pharming"], 1, "Spam."),
 M(7, "7.2", 104, "easy", "The type of harmful software that secretly monitors user activity is:", ["spam", "cookies", "spyware", "pharming"], 2, "Model paper MCQ."),
 M(7, "7.2", 104, "easy", "Small files that websites store on your device to remember login details are:", ["cookies", "viruses", "patents", "spam"], 0, "Cookies."),
 M(7, "7.2", 104, "medium", "An email pretending to be from your bank asking for your account details is:", ["pharming", "phishing", "spam filter", "cookie"], 1, "Phishing."),
 M(7, "7.2", 105, "medium", "A threat that redirects users to fake websites without their knowledge is:", ["phishing", "spam", "spyware", "pharming"], 3, "Model paper MCQ."),
 M(7, "7.2", 105, "easy", "Software that protects a computer from harmful programs is:", ["spam filter", "antivirus software", "cookie manager", "browser"], 1, "Antivirus."),
 M(7, "7.4", 109, "medium", "Which is a negative impact of computing on individuals?", ["online learning", "screen addiction and health problems", "e-banking", "telemedicine"], 1, "Negative impacts."),
 M(7, "7.5", 110, "easy", "Using technology safely, respectfully and responsibly is called:", ["digital citizenship", "pharming", "cloud computing", "piracy"], 0, "Digital citizenship."),
 M(7, "7.5", 112, "medium", "Adding alt text to images on a website helps:", ["hackers", "visually impaired users using screen readers", "cookies", "spam filters"], 1, "Accessible digital content."),
 M(7, "7.5", 111, "medium", "Humans and AI systems working together to solve problems is:", ["human-machine collaboration", "phishing", "piracy", "spamming"], 0, "Collaborative problem solving."),
 # ---- Unit 8: Online Research and Digital Literacy
 M(8, "8.1", 115, "easy", "Finding information on the internet about a topic is called:", ["online research", "data cleaning", "programming", "pharming"], 0, "Online research."),
 M(8, "8.1", 116, "medium", "Research done by businesses to understand customers and competitors is:", ["academic research", "market research", "fact-checking", "health research"], 1, "Types of online research."),
 M(8, "8.1", 116, "medium", "Checking several reliable sources to confirm whether information is correct is:", ["fact-checking research", "market research", "general research", "plagiarism"], 0, "Verification."),
 M(8, "8.1", 116, "easy", "The ability to use digital tools to find, understand, create and share information is:", ["digital literacy", "digital divide", "piracy", "e-commerce"], 0, "Digital literacy."),
 M(8, "8.2", 118, "easy", "The Boolean operator used to exclude a term from search results is:", ["OR", "AND", "NOT", "NEITHER"], 2, "Model paper MCQ."),
 M(8, "8.2", 118, "medium", "The Boolean operator that finds pages containing either of two words is:", ["AND", "OR", "NOT", "NEAR"], 1, "Broadens search."),
 M(8, "8.2", 117, "medium", "Articles checked by other experts before publication are called:", ["blogs", "peer-reviewed articles", "advertisements", "social posts"], 1, "Trustworthy sources."),
 M(8, "8.3", 119, "easy", "Taking permission from participants before involving them in research is:", ["confidentiality", "informed consent", "integrity", "plagiarism"], 1, "Research ethics principle."),
 M(8, "8.3", 119, "medium", "Copying someone's work and presenting it as your own violates the principle of:", ["confidentiality", "integrity", "consent", "respect"], 1, "Plagiarism breaks integrity."),
 M(8, "8.4", 119, "easy", "Which of the following does not fall under intellectual property?", ["copyright", "trademark", "patent", "physical property"], 3, "Model paper MCQ."),
 M(8, "8.4", 120, "easy", "The logo of a company that distinguishes its products is protected as a:", ["patent", "trademark", "copyright", "trade secret"], 1, "Trademark."),
 M(8, "8.4", 120, "medium", "An exclusive right granted for a new invention is a:", ["copyright", "patent", "trademark", "design"], 1, "Patent."),
 M(8, "8.4", 120, "medium", "Books, songs, films and software are protected by:", ["patents", "copyrights", "trademarks", "industrial designs"], 1, "Copyright."),
 M(8, "8.4", 121, "medium", "The secret recipe of a soft drink company is protected as a:", ["trade secret", "patent", "copyright", "trademark"], 0, "Confidential business information."),
 # ---- Unit 9: Entrepreneurship in Digital Age (9.5 removed)
 M(9, "9.1", 126, "easy", "The first step of design thinking is:", ["prototype", "empathize", "test", "ideate"], 1, "Empathize, define, ideate, prototype, test."),
 M(9, "9.1", 126, "medium", "A technique commonly used in the ideate stage of design thinking is:", ["SWOT analysis", "brainstorming", "lean manufacturing", "data mining"], 1, "Generate many ideas."),
 M(9, "9.1", 126, "medium", "A simple early model of an idea made to test it is a:", ["prototype", "business plan", "pitch", "patent"], 0, "Prototype."),
 M(9, "9.2", 127, "easy", "A brief overview of the business idea at the start of a business plan is the:", ["market analysis", "executive summary", "financial plan", "pitch"], 1, "Executive summary."),
 M(9, "9.2", 127, "medium", "The part of a business plan that studies customers and competitors is the:", ["executive summary", "market analysis", "products section", "financial plan"], 1, "Market analysis."),
 M(9, "9.3", 129, "medium", "Research that collects numerical data such as sales figures is:", ["qualitative research", "quantitative research", "design thinking", "pitching"], 1, "Numbers and statistics."),
 M(9, "9.3", 129, "medium", "A small group of customers discussing a product with a moderator is a:", ["survey", "focus group", "prototype", "pitch"], 1, "Focus group."),
 M(9, "9.3", 131, "easy", "A short presentation to convince investors about a business idea is a:", ["business pitch", "business plan", "prototype", "survey"], 0, "Pitch."),
 M(9, "9.4", 132, "medium", "A plan describing how a business will promote and sell its products is a:", ["marketing plan", "loan plan", "prototype", "terms of use"], 0, "Marketing and sales strategy."),
 M(9, "9.8", 138, "easy", "The primary goal of entrepreneurship is:", ["to create new technologies only", "to manage finances", "to solve problems and create value", "to compete with large corporations"], 2, "Model paper MCQ."),
 M(9, "9.7", 137, "medium", "Repeatedly improving a product based on feedback is called:", ["iteration", "collaboration", "pitching", "storytelling"], 0, "Iteration."),
 M(9, "9.6", 135, "medium", "Using a story to connect a brand with customers' feelings is:", ["storytelling", "budgeting", "prototyping", "iteration"], 0, "Storytelling."),
]

SHORT = [
 # ---- Unit 6 (SQ 1, 2 removed)
 S(6, "6.6", 98, "medium", "What is edge computing and how does it benefit data processing?", "Processing data near its source (devices, local servers) instead of a far cloud data centre; it reduces delay (latency) and bandwidth and allows real-time decisions."),
 S(6, "6.6", 98, "medium", "Describe the concept of serverless architecture.", "Developers write and deploy functions while the cloud provider runs and manages servers automatically; code runs only when triggered and is billed per use (AWS Lambda)."),
 S(6, "6.6", 98, "medium", "What advantages do serverless architectures offer to developers?", "No server management, automatic scaling, pay only for execution time, faster development and deployment."),
 S(6, "6.6", 98, "medium", "How does edge computing improve the efficiency of autonomous vehicles?", "Sensor data is processed inside or near the vehicle, so it can brake or turn in milliseconds without waiting for a distant cloud."),
 S(6, "6.2", 88, "medium", "Differentiate between elasticity and on-demand access in cloud computing.", "Elasticity: resources automatically increase or decrease with workload. On-demand access: users get resources whenever they need them, self-service, without waiting for the provider."),
 S(6, "6.2", 89, "easy", "What do you mean by PaaS? Give an example.", "Platform as a Service provides a ready platform (OS, runtime, database, tools) to build and run apps without managing hardware, e.g. Google App Engine, Heroku."),
 S(6, "6.2", 89, "easy", "Differentiate between IaaS and SaaS.", "IaaS rents basic infrastructure (virtual machines, storage) that users manage, e.g. AWS EC2. SaaS gives complete software used through a browser, e.g. Gmail, Office 365."),
 S(6, "6.2", 88, "easy", "What is virtualization?", "Creating several virtual computers (VMs) on one physical machine using software (hypervisor), so hardware is shared efficiently."),
 S(6, "6.2", 90, "medium", "Differentiate between public and private cloud.", "Public cloud is owned by a provider and shared by many users over the internet (AWS, Azure). Private cloud is used by one organization, with more control and security (a bank's own cloud)."),
 S(6, "6.3", 91, "easy", "Write two applications of cloud computing.", "Data storage and backup (Google Drive), web hosting and content delivery, machine learning and AI services, online collaboration."),
 S(6, "6.3", 91, "medium", "Write two implications of cloud computing.", "Data security and privacy concerns, cost savings vs hidden costs, easy scalability, compliance with data laws, dependence on internet."),
 S(6, "6.1", 87, "easy", "What are emerging technologies? Give two examples.", "New and fast-developing technologies that are changing society, e.g. cloud computing, artificial intelligence, edge computing, Internet of Things."),
 S(6, "6.2", 88, "easy", "What is scalability in cloud computing?", "The ability to increase or decrease computing resources (storage, servers) to handle more or fewer users."),
 # ---- Unit 7 (SQ 3 removed)
 S(7, "7.1", 101, "medium", "Why is it important for users to understand the Terms of Use?", "They tell users their rights and obligations, how their data will be used, fees and limits, and the consequences of misuse, so users can make informed decisions and avoid legal problems."),
 S(7, "7.2", 105, "medium", "Differentiate between phishing and pharming.", "Phishing tricks users through fake emails or messages to give personal details. Pharming secretly redirects users from a real website to a fake one, even if they type the correct address."),
 S(7, "7.5", 110, "medium", "What are the key steps in evaluating information sources?", "Check the author and publisher, accuracy (compare with other sources), date (currency), purpose or bias, and evidence or references."),
 S(7, "7.5", 110, "medium", "How does responsible data sharing contribute to ethical use of information?", "Sharing only with permission, protecting private data and sharing accurate information builds trust, protects privacy and prevents misuse and misinformation."),
 S(7, "7.1", 102, "easy", "Name four common clauses of Terms of Use.", "User obligations, limitation of liability, privacy and data use, intellectual property rights, termination of service."),
 S(7, "7.2", 104, "easy", "What is spyware? Give an example.", "Harmful software that secretly monitors a user's activities and steals information, e.g. hidden in a free app from an unreliable source."),
 S(7, "7.2", 104, "medium", "What are cookies? How can they affect privacy?", "Small files stored by websites to remember logins and preferences; they can also track browsing to show targeted adverts, so they should be managed."),
 S(7, "7.2", 105, "easy", "How do spam filters help users?", "They automatically detect unwanted emails and move them to a spam folder or delete them."),
 S(7, "7.2", 106, "medium", "How can we guard against pharming?", "Check the website address and HTTPS padlock, use trusted DNS and security software, keep systems updated and avoid entering data on suspicious-looking pages."),
 S(7, "7.1", 103, "medium", "What are the legal ramifications of violating Terms of Use?", "Users may be fined, sued, have accounts suspended or banned; e.g. using unlicensed software can lead to legal action for piracy."),
 S(7, "7.4", 109, "easy", "Write two positive impacts of computing on society.", "Online education and e-learning, e-banking and e-commerce, telemedicine, faster communication."),
 S(7, "7.5", 110, "easy", "What is digital citizenship?", "Responsible, safe, ethical and respectful use of technology and the internet."),
 S(7, "7.5", 112, "medium", "How can digital content be made accessible?", "Use alt text for images, captions for videos, readable fonts and contrast, keyboard navigation and screen-reader friendly design, and get user feedback."),
 # ---- Unit 8 (all live)
 S(8, "8.1", 116, "medium", "How can one ensure the reliability of information found in online research?", "Use trusted sources (government, educational, peer-reviewed), check the author and date, compare with other sources and look for evidence."),
 S(8, "8.1", 116, "easy", "Why is it important to evaluate the reliability of online sources?", "Much online information is false, outdated or biased; evaluation ensures we use correct information and avoid spreading misinformation."),
 S(8, "8.2", 118, "medium", "Why should specific keywords be used when searching online?", "Specific keywords give relevant, focused results and save time, e.g. 'modern irrigation techniques for wheat' instead of 'farming'."),
 S(8, "8.4", 120, "easy", "Describe the purpose of a trademark.", "A trademark (logo, name, sign) identifies a company's goods or services, distinguishes them from others and builds brand recognition."),
 S(8, "8.4", 120, "medium", "How does copyright differ from patent protection?", "Copyright protects creative works (books, music, software) automatically and for a long time. A patent protects a new invention, must be applied for and lasts for a limited period."),
 S(8, "8.1", 116, "easy", "Name four types of online research.", "General information, academic, market, fact-checking and health research."),
 S(8, "8.1", 116, "medium", "Name the key components of digital literacy.", "Using technology, searching for information, evaluating sources, creating digital content and online safety and privacy."),
 S(8, "8.3", 118, "easy", "What are research ethics?", "Principles that make research honest, respectful and fair, protecting participants and the integrity of results."),
 S(8, "8.3", 119, "medium", "Write four key principles of research ethics.", "Informed consent, confidentiality, integrity (no falsifying or plagiarism) and respect for participants."),
 S(8, "8.4", 121, "easy", "What is a trade secret? Give an example.", "Confidential business information that gives a competitive advantage, e.g. a secret food recipe or formula."),
 S(8, "8.2", 117, "medium", "How do online libraries and research databases help students?", "They give access to reliable academic journals, books and peer-reviewed articles, with search filters by date, author or subject."),
 S(8, "8.4", 121, "medium", "How can you protect your intellectual property?", "Register patents, trademarks and copyrights, use non-disclosure agreements, keep trade secrets confidential and take legal action against infringement."),
 # ---- Unit 9 (SQ 7 removed)
 S(9, "9.8", 138, "easy", "Briefly define entrepreneurship.", "Identifying a problem or opportunity and starting a business that offers a new or better solution, taking risks to create value."),
 S(9, "9.1", 126, "easy", "What is the main focus of design thinking?", "Understanding users' needs deeply (empathy) and creating, testing and improving solutions centred on the user."),
 S(9, "9.2", 127, "medium", "List the key steps (parts) involved in creating a business plan.", "Executive summary, business description, market analysis, products or services, marketing and sales strategy, and financial plan."),
 S(9, "9.3", 129, "medium", "Why is market research important for a new business?", "It shows customers' needs, market size, prices and competitors, so the business can make informed decisions and reduce risk."),
 S(9, "9.3", 132, "medium", "Explain the importance of a business pitch.", "A pitch briefly and convincingly presents the idea to investors or partners to get funding, support and feedback."),
 S(9, "9.6", 135, "medium", "How can storytelling benefit a business?", "Stories make a brand memorable, build emotional connection and trust with customers and explain products clearly."),
 S(9, "9.7", 136, "medium", "Why is collaboration important in the entrepreneurial process?", "Teams combine different skills and ideas, share work, solve problems faster and create better products."),
 S(9, "9.1", 126, "easy", "Write the five stages of design thinking.", "Empathize, define, ideate, prototype and test."),
 S(9, "9.3", 129, "medium", "Differentiate between qualitative and quantitative research.", "Qualitative research collects opinions and reasons (interviews, focus groups). Quantitative research collects numerical data (surveys with ratings, sales figures)."),
 S(9, "9.2", 128, "easy", "Name two digital tools used for creating a business plan or for teamwork.", "Word processors/Google Docs, spreadsheets, LivePlan; collaboration tools like Google Drive, Trello, Slack, Zoom."),
 S(9, "9.8", 138, "medium", "Differentiate between innovation and creativity.", "Creativity is producing new ideas; innovation is turning those ideas into useful products, services or processes."),
 S(9, "9.4", 133, "medium", "Why is understanding customer needs important for marketing?", "Products and messages that match needs attract and keep customers, increasing sales and loyalty."),
]

LONG_A = [
 # ---- Unit 6 (LQ 1, 2, 3, 5 live)
 L(6, "6.2", 90, "medium", "Define cloud deployment models and assess the differences among them.", "Public cloud: shared by many users, owned by provider, low cost, less control (AWS, Azure). Private cloud: one organization, more security and control, costly. Hybrid cloud: mix of public and private, flexible (bank keeps sensitive data private, uses public for apps). Multi-cloud: services from several providers to avoid vendor lock-in."),
 L(6, "6.2", 89, "medium", "Classify the types of cloud services and compare them.", "IaaS: virtual machines, storage, networks; user manages OS and apps (AWS EC2). PaaS: platform with runtime, database, tools; user manages only apps (Google App Engine). SaaS: complete software over internet; user just uses it (Gmail, Office 365). Control decreases and convenience increases from IaaS to SaaS."),
 L(6, "6.6", 98, "medium", "Discuss the advancements and benefits of edge computing in modern technology.", "Processing at or near the data source (IoT devices, local servers, 5G towers). Benefits: low latency for real-time apps (self-driving cars, smart traffic, health monitors), less bandwidth and cloud cost, works with poor connectivity, better privacy as data stays local."),
]

LONG_B = [
 L(6, "6.2", 88, "medium", "Explain the basic concepts of cloud computing: virtualization, scalability, elasticity and on-demand access.", "Virtualization: many virtual machines on one physical server. Scalability: add resources to handle growth. Elasticity: resources grow and shrink automatically with demand. On-demand access: self-service resources whenever needed, pay as you go."),
 L(6, "6.3", 91, "medium", "Explain the applications and implications of cloud computing.", "Applications: data storage and backup, web hosting and content delivery, machine learning and AI in the cloud. Implications: data security and privacy, scalability and resource management, cost considerations, compliance and regulatory issues, internet dependence."),
 L(6, "6.2", 90, "medium", "Describe cloud deployment models with examples.", "Public (Google Cloud for a startup website), private (a bank's own data centre cloud), hybrid (university keeps student records private and uses public cloud for its website), multi-cloud (company uses AWS for storage and Azure for AI)."),
]

LONG_A += [
 # ---- Unit 7 is Q9 (LQ 1, 3, 4 live)
 L(7, "7.1", 102, "medium", "Explain the common clauses found in Terms of Use and how they protect both the service provider and the user.", "User obligations (rules users must follow, e.g. Careem valid phone number) protect provider from misuse. Limitation of liability (bank app downtime) protects provider. Privacy and data use (how WhatsApp stores messages) protects users. Intellectual property (news website content) protects provider's content. Termination of service (Facebook suspends violators) protects community and provider; users know the rules clearly."),
 L(7, "7.5", 110, "medium", "Explain how critical thinking skills contribute to responsible information utilization. Give real-life examples.", "Critical thinking means questioning and evaluating information: checking source, evidence, bias and date before believing or sharing. Examples: verifying a viral health remedy with WHO/doctor sites before forwarding; checking a news story on several reliable channels; comparing product reviews before buying. It prevents misinformation and leads to better decisions."),
 L(7, "7.5", 111, "medium", "Discuss the importance of collaborative problem solving in a digital environment. How can human-machine collaboration enhance it?", "Teams use online tools (Google Docs, Teams) to share knowledge, work across places and solve problems faster. Human-machine collaboration: AI analyses large data, suggests solutions, automates routine tasks while humans give judgement and creativity, e.g. doctors with AI diagnosis tools, engineers with simulation software."),
 L(7, "7.2", 104, "medium", "Explain the types of privacy and security threats and techniques to prevent them.", "Threats: spam, spyware, cookies (tracking), phishing, pharming. Prevention: spam filters, antivirus/anti-spyware software, cookie management, recognizing phishing (check sender, links, never share passwords), guarding against pharming (check URL/HTTPS, secure DNS, updates)."),
 L(7, "7.4", 108, "medium", "Discuss the positive and negative impacts of computing on individuals and society.", "Positive: online education, e-commerce, e-banking, telemedicine, communication, jobs in IT, efficiency. Negative: cyber crime, privacy loss, screen addiction, health problems, misinformation, job loss by automation, social isolation."),
]

LONG_B += [
 L(7, "7.1", 102, "medium", "Explain the importance of Terms of Use with examples.", "Protection of rights (Foodpanda: what happens if order is wrong), clarity and transparency (mobile payment limits and fees), legal safeguards for business (education platform forbids sharing course content). Also ethical considerations and personal rights (privacy, to be informed, withdraw consent)."),
 L(7, "7.2", 104, "medium", "Differentiate between spam, spyware, cookies, phishing and pharming with examples.", "Spam: unwanted messages (promotional SMS). Spyware: secretly monitors activity (free app from unreliable site). Cookies: small files storing preferences that may track browsing. Phishing: fake email from 'bank' asking for details. Pharming: redirect to fake bank site."),
 L(7, "7.5", 110, "medium", "Explain digital citizenship and the ethical use of information.", "Responsible digital behaviour (respect, no cyberbullying, protect privacy), ethical use of information (responsible data sharing, avoiding plagiarism and misinformation), cybersecurity awareness (strong passwords, updates), collaboration and creating accessible content."),
 L(7, "7.5", 112, "medium", "How can accessible digital content be created?", "Design for accessibility: alt text for images, captions/transcripts for videos, clear fonts and colour contrast, simple language, keyboard navigation, screen-reader support; collect user feedback and improve."),
 L(7, "7.1", 103, "medium", "Explain legal ramifications, ethical considerations and personal rights in Terms of Use.", "Legal: violations can lead to fines, lawsuits, bans (software piracy). Ethical: terms should be fair, clear, not deceptive (online course stating certificates and fees). Personal rights: privacy, to be informed, to withdraw consent, access and correct personal data (Pakistan's Personal Data Protection Bill)."),
 # ---- Unit 8 (LQ 1, 2 live)
 L(8, "8.1", 116, "medium", "Discuss the different types of online research and their purposes with examples.", "General information (Google search on a topic), academic (journals and books for assignments), market (trends, customers, competitors for a new product), fact-checking (verify news from several sources), health (symptoms, treatments from trusted medical sites)."),
 L(8, "8.1", 116, "medium", "Explain digital literacy and its key components. How does it help in effective use of digital tools?", "Ability to use digital tools to find, understand, create and share information. Components: using technology, searching for information, evaluating sources, creating digital content, online safety and privacy. Helps students and professionals work efficiently, avoid false information and stay safe."),
 L(8, "8.4", 119, "medium", "What is intellectual property? Explain its types with examples.", "Legal rights over creations of the mind. Patents (new solar panel), trademarks (National Foods logo), copyrights (novel, software), industrial designs (unique bottle shape), trade secrets (secret recipe)."),
]

LONG_B += [
 L(8, "8.3", 118, "medium", "Explain research ethics, their importance and key principles.", "Principles making research honest and fair. Importance: trustworthy findings, protects participants, credibility. Principles: informed consent, confidentiality, integrity (no falsification or plagiarism), respect for participants."),
 L(8, "8.2", 117, "medium", "Explain how to utilize digital resources: online libraries, research databases and managing digital information.", "Access academic journals (peer-reviewed) through school/university portals and open-access sites; use specific keywords, Boolean operators and filters (date, author, subject); save and organize articles in folders, take notes, use reference managers."),
 L(8, "8.4", 121, "medium", "Explain the importance of intellectual property and how to protect it.", "Rewards creators, encourages innovation, builds brands, helps economy. Protection: register patents, trademarks, copyrights and designs; use contracts and NDAs; keep secrets confidential; monitor and act against infringement."),
 # ---- Unit 9 (LQ 1-5 live)
 L(9, "9.1", 126, "medium", "Discuss the importance of design thinking in developing business solutions.", "User-centred method: empathize (understand users), define (state problem), ideate (brainstorm), prototype (simple model), test (feedback and improve). Helps businesses create products people really need, reduces risk, encourages creativity, e.g. a food ordering app designed around user experience."),
 L(9, "9.2", 127, "medium", "Explain the process of creating a business plan and why each step is important.", "Executive summary (quick overview for investors), business description (what and for whom), market analysis (customers, competitors), products/services (features and benefits), marketing and sales strategy (attract and keep customers), financial plan (budget, funding, revenue). Each step guides decisions and convinces investors."),
 L(9, "9.3", 129, "medium", "How does market insight influence business decisions? Give examples.", "Market research (surveys, focus groups, qualitative and quantitative data) shows needs, trends and competition. Businesses decide products, prices, locations and advertising, e.g. a café adds healthy menu after survey; a clothing brand stocks trending designs."),
 L(9, "9.4", 132, "medium", "What are the essential components of a marketing and sales strategy? How can they be tailored for different markets?", "Understanding the market (target customers), marketing plan (product, price, place, promotion), sales tactics, understanding customer needs and feedback. Tailoring: social media for youth, local fairs/radio in rural areas, language and price adjusted to the market."),
 L(9, "9.6", 135, "medium", "Discuss the role of communication and storytelling in building a brand and connecting with customers.", "Clear communication explains value and builds trust; storytelling gives the brand a human face and emotional connection, making it memorable (founder's journey, customer success stories). Developed through practice, listening and feedback."),
]

LONG_A += [
 L(8, "8.2", 118, "medium", "Explain effective navigation and management of digital information during online research.", "Use specific keywords, advanced search, Boolean operators (AND, OR, NOT) and filters (date, author, subject); choose reliable databases; save and organize copies in folders, take notes on key points, keep track of sources with reference managers."),
 L(9, "9.3", 131, "medium", "What is a business pitch? Explain the steps to pitch an idea and its importance.", "A short persuasive presentation of a business idea. Steps: introduce yourself, state the problem, present the solution, explain market and competition, business model, team, and the ask (funding). Importance: attracts investors, partners and customers; gets feedback."),
 L(9, "9.7", 136, "medium", "Explain collaboration and iteration and their importance in entrepreneurship.", "Collaboration: working together and sharing skills (developers, designers, marketers) using tools like Google Drive and Trello. Iteration: repeating build-test-improve cycles based on feedback. Together they give better products faster with less risk."),
 L(9, "9.8", 137, "medium", "Explain innovation and creativity. How can they be fostered in a business?", "Creativity: generating new ideas; innovation: implementing them into products or processes (e.g. mobile banking). Fostering: brainstorming, encourage risk-taking and learning from failure, diverse teams, time for experiments, rewards for ideas, customer feedback."),
 L(6, "6.6", 97, "medium", "Explain future trends in cloud computing: edge computing and serverless architectures.", "Edge computing processes data near its source for low latency (autonomous vehicles, IoT). Serverless: developers deploy functions, the provider manages servers, automatic scaling, pay per execution (AWS Lambda). Both make applications faster, cheaper and easier to build."),
]

LONG_B += [
 L(9, "9.1", 126, "medium", "Explain the five stages of design thinking with an example.", "School bag example: empathize (ask students about heavy bags), define (need light, durable, spacious bag), ideate (padding, compartments), prototype (cardboard/fabric model), test (students try it, give feedback, improve)."),
 L(9, "9.3", 129, "medium", "Explain market research techniques.", "Qualitative (interviews, focus groups - opinions and reasons) and quantitative (surveys, sales data - numbers); customer surveys and focus groups; analysing market data with digital tools to find trends and make decisions."),
]

# units 8 and 9: keep parts (a) and (b) balanced (one 8-mark question = (a) + (b) from the same unit)
for _ch in (8, 9):
    while sum(q["ch"] == _ch for q in LONG_B) - sum(q["ch"] == _ch for q in LONG_A) > 1:
        _k = next(i for i, q in enumerate(LONG_B) if q["ch"] == _ch)
        LONG_A.append(LONG_B.pop(_k))
