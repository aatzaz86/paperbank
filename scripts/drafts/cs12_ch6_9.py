# Class 12 Computer Science & Entrepreneurship (Punjab, PECTAA 2026, English medium; 2027 exam) - draft questions, units 6-9.
# Written in our own words following the textbook. Page = printed page number (PDF page - 4).
# ALP 2026-27 (Notification 1258) removals avoided: 6.8 validation and model improvement, 6.9 predictive modeling and causality,
# 6.10 ML tools and platforms; 7.5 data visualization for hypothesis testing; 8.2 cultural and ethical implications of AI;
# 9.3 digital collaboration and equity, 9.5 ethical, legal and environmental impacts of computing.
# Deleted exercise questions are not used. One 8-mark question per unit, kept as parts (a) and (b) of 4 marks each.

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans, kind="descriptive")

MCQ = [
 # ---- Unit 6: Data and Analytics
 M(6, "6.3", 74, "easy", "Machine learning allows systems to:", ["work without data", "learn from data and improve performance", "only store data", "replace databases"], 1, "Learning from examples."),
 M(6, "6.1", 72, "easy", "Data science combines statistics, programming and:", ["painting", "domain knowledge", "hardware repair", "networking only"], 1, "To extract insights from data."),
 M(6, "6.2", 73, "easy", "Images, videos and social media posts are examples of:", ["structured data", "unstructured data", "metadata only", "relational tables"], 1, "No fixed table format."),
 M(6, "6.4", 75, "medium", "Learning from labelled data is called:", ["unsupervised learning", "supervised learning", "reinforcement learning", "clustering"], 1, "Input–output pairs."),
 M(6, "6.4", 75, "medium", "Grouping customers into segments without labels is an example of:", ["classification", "regression", "clustering (unsupervised learning)", "reinforcement learning"], 2, "Finds hidden groups."),
 M(6, "6.4", 76, "medium", "An agent learning by rewards and penalties uses:", ["supervised learning", "unsupervised learning", "reinforcement learning", "data cleaning"], 2, "Trial and error."),
 M(6, "6.6", 77, "medium", "Splitting data into training and testing sets is done to:", ["increase data size", "evaluate the model on unseen data", "remove all errors", "label the data"], 1, "Check generalization."),
 M(6, "6.6", 77, "easy", "Removing duplicates and filling missing values is called:", ["data cleaning", "data mining", "deployment", "encryption"], 0, "Data preprocessing."),
 M(6, "6.7", 81, "medium", "Accuracy of a classifier is:", ["TP/(TP + FP)", "correct predictions/total predictions", "TP/(TP + FN)", "FP/(FP + TN)"], 1, "(TP + TN)/total."),
 M(6, "6.7", 82, "medium", "Precision is defined as:", ["TP/(TP + FP)", "TP/(TP + FN)", "TN/(TN + FP)", "(TP + TN)/total"], 0, "Correct among predicted positives."),
 M(6, "6.7", 82, "medium", "The harmonic mean of precision and recall is the:", ["accuracy", "F1-score", "error rate", "p-value"], 1, "Balances both."),

 # ---- Unit 7: Hypothesis Testing
 M(7, "7.1", 89, "easy", "A hypothesis is a:", ["final result", "test value", "proposed explanation that can be tested", "dataset"], 2, "Testable statement."),
 M(7, "7.3", 91, "easy", "The hypothesis that states there is no effect or no difference is the:", ["alternative hypothesis", "null hypothesis", "research question", "conclusion"], 1, "H₀."),
 M(7, "7.3", 92, "medium", "Which of the following is a test statistic?", ["mean", "t-value", "mode", "median"], 1, "Computed from sample to test H₀."),
 M(7, "7.3", 92, "medium", "If the p-value is less than the significance level α, we:", ["accept H₀", "reject H₀", "collect no data", "change α"], 1, "Evidence against H₀."),
 M(7, "7.3", 92, "medium", "The commonly used significance level is:", ["0.5", "0.05", "5", "0.95"], 1, "5%."),
 M(7, "7.3", 93, "medium", "Rejecting a true null hypothesis is a:", ["Type I error", "Type II error", "correct decision", "sampling frame"], 0, "False positive."),
 M(7, "7.3", 93, "medium", "Failing to reject a false null hypothesis is a:", ["Type I error", "Type II error", "p-value", "bias"], 1, "False negative."),
 M(7, "7.4", 93, "medium", "The first step in performing a hypothesis test is to:", ["calculate the p-value", "state the null and alternative hypotheses", "draw a conclusion", "plot a graph"], 1, "Define H₀ and Hₐ."),
 M(7, "7.6", 97, "medium", "Deleting inconvenient data points to support a hypothesis is:", ["good practice", "data manipulation (unethical)", "data cleaning always", "required"], 1, "Ethical issue."),
 M(7, "7.7", 98, "easy", "Results of a hypothesis test should be communicated:", ["with hidden methods", "clearly, honestly and with limitations", "only if significant", "without data"], 1, "Transparency."),

 # ---- Unit 8: Applications of Computer Science
 M(8, "8.1", 103, "easy", "Which of the following is an example of cloud computing?", ["AWS", "MS Word installed offline", "smartwatch", "USB flash drive"], 0, "Amazon Web Services."),
 M(8, "8.1", 105, "easy", "A network of physical devices with sensors connected to the internet is called:", ["blockchain", "Internet of Things", "cloud storage", "virtual reality"], 1, "IoT."),
 M(8, "8.1", 104, "medium", "Blockchain is best described as a:", ["central database owned by one bank", "decentralized, tamper-resistant distributed ledger", "type of virus", "programming language"], 1, "Blocks linked by hashes."),
 M(8, "8.1", 103, "medium", "The ability of machines to perform tasks needing human intelligence is:", ["IoT", "artificial intelligence", "cloud computing", "networking"], 1, "AI."),
 M(8, "8.1", 107, "medium", "Providing software over the internet on subscription is:", ["IaaS", "PaaS", "SaaS", "LAN"], 2, "Software as a Service, e.g. Google Docs."),
 M(8, "8.3", 111, "medium", "Using IoT sensors to monitor soil moisture for irrigation is an example of:", ["smart agriculture", "e-waste", "blockchain mining", "cyberbullying"], 0, "Emerging tech for Pakistan."),
 M(8, "8.4", 113, "medium", "Rules made by government to guide the safe use of technology are called:", ["algorithms", "policies and regulations", "protocols", "hardware"], 1, "Responsible innovation."),
 M(8, "8.4", 114, "medium", "Responsible innovation requires technology to be:", ["profit-only", "safe, fair, transparent and accountable", "secret", "unregulated"], 1, "Principles."),
 M(8, "8.1", 104, "medium", "In blockchain, each block is linked to the previous one by its:", ["IP address", "hash", "password", "file name"], 1, "Changing data breaks the chain."),
 M(8, "8.3", 111, "medium", "A mobile app that gives farmers weather and crop prices is an application for:", ["agriculture", "gaming", "entertainment only", "hacking"], 0, "Designing apps for Pakistan."),

 # ---- Unit 9: Cybersecurity and Safe Digital Collaboration
 M(9, "9.2", 123, "easy", "What is the main danger of downloading unknown software?", ["faster browsing", "malware infection", "getting rewards", "extra storage"], 1, "Viruses, spyware, ransomware."),
 M(9, "9.2", 122, "easy", "Fake emails that trick users into giving passwords are called:", ["spam filters", "phishing", "firewalls", "encryption"], 1, "Social engineering."),
 M(9, "9.1", 120, "medium", "Two-factor authentication requires:", ["two passwords only", "a password plus a second proof such as an OTP", "two usernames", "two computers"], 1, "Extra layer of security."),
 M(9, "9.2", 122, "medium", "Malware that locks files and demands payment is:", ["adware", "ransomware", "spyware", "worm"], 1, "Ransom."),
 M(9, "9.2", 123, "medium", "Verifying identity using fingerprint or face is:", ["encryption", "biometric verification", "phishing", "backup"], 1, "Biometrics."),
 M(9, "9.1", 119, "easy", "Which is a strong password?", ["123456", "password", "Ali2007", "T#7k!vR2@q"], 3, "Mix of characters, long."),
 M(9, "9.1", 120, "medium", "Reading a privacy policy helps a user to know:", ["the app's colour scheme", "how personal data is collected, used and shared", "download speed", "the app price only"], 1, "Data protection."),
 M(9, "9.4", 128, "medium", "Selling goods through websites such as Daraz is called:", ["e-commerce", "cyberbullying", "phishing", "cloud backup"], 0, "Online marketplace."),
 M(9, "9.4", 128, "medium", "Working for different clients online on a project basis is:", ["freelancing", "hacking", "spamming", "mining"], 0, "Remote work."),
 M(9, "9.2", 123, "medium", "HTTPS and encryption are used to:", ["slow the network", "transmit data securely", "delete data", "create malware"], 1, "Secure transmission."),
]

SHORT = [
 # ---- Unit 6
 S(6, "6.1", 72, "easy", "What is data science?", "An interdisciplinary field that uses statistics, programming and domain knowledge to collect, clean, analyse and interpret data to make decisions."),
 S(6, "6.2", 73, "easy", "Differentiate between structured and unstructured data.", "Structured data is organized in rows and columns (tables, spreadsheets); unstructured data has no fixed format (text, images, videos)."),
 S(6, "6.3", 74, "easy", "Why do we use machine learning?", "To let computers learn patterns from data and make predictions or decisions without being explicitly programmed, e.g. spam detection, recommendations."),
 S(6, "6.4", 75, "medium", "What is the primary difference between supervised and unsupervised learning?", "Supervised learning trains on labelled data to predict known outputs (classification, regression); unsupervised learning finds hidden patterns in unlabelled data (clustering)."),
 S(6, "6.4", 76, "medium", "What is reinforcement learning? Give an example.", "An agent learns by interacting with an environment and receiving rewards or penalties, e.g. a robot or game-playing program improving by trial and error."),
 S(6, "6.5", 76, "easy", "Give two applications of machine learning.", "Medical diagnosis, fraud detection, recommendation systems, speech recognition, self-driving cars."),
 S(6, "6.6", 77, "medium", "Name the steps of building a machine learning model.", "Define problem, collect data, clean/preprocess data, select features, split into training and testing sets, train the model, evaluate, then deploy."),
 S(6, "6.7", 81, "medium", "What is a confusion matrix?", "A table comparing predicted and actual classes: true positives, true negatives, false positives and false negatives; used to compute accuracy, precision and recall."),
 S(6, "6.7", 82, "medium", "Differentiate between precision and recall.", "Precision = TP/(TP + FP): how many predicted positives are correct. Recall = TP/(TP + FN): how many actual positives were found."),
 S(6, "6.7", 82, "medium", "A model gives TP = 40, FP = 10, FN = 10, TN = 40. Find accuracy and precision.", "Accuracy = 80/100 = 0.80; precision = 40/50 = 0.80."),

 # ---- Unit 7
 S(7, "7.1", 89, "easy", "What is hypothesis testing?", "A statistical method that uses sample data to decide whether there is enough evidence to reject a claim (null hypothesis) about a population."),
 S(7, "7.3", 91, "easy", "What is the main difference between the null hypothesis (H₀) and the alternative hypothesis (Hₐ)?", "H₀ states no effect or no difference (status quo); Hₐ states the effect or difference the researcher wants to show."),
 S(7, "7.3", 92, "medium", "Why is the p-value important in hypothesis testing?", "It is the probability of getting results as extreme as observed if H₀ is true; a small p-value (< α) gives evidence to reject H₀."),
 S(7, "7.3", 92, "medium", "If H₀ is rejected at α = 0.05, what is the chance of rejecting a true hypothesis?", "5%; α is the probability of a Type I error."),
 S(7, "7.3", 93, "medium", "Differentiate between Type I and Type II errors.", "Type I: rejecting H₀ when it is true (false positive, probability α). Type II: failing to reject H₀ when it is false (false negative, probability β)."),
 S(7, "7.3", 92, "medium", "What is a significance level?", "The threshold probability α (commonly 0.05) for rejecting H₀; it is the maximum risk of a Type I error the researcher accepts."),
 S(7, "7.4", 93, "medium", "List the steps of performing a hypothesis test.", "State H₀ and Hₐ, choose α, collect data and compute the test statistic, find the p-value, compare with α and decide, then state the conclusion."),
 S(7, "7.6", 97, "medium", "Why is it unethical to delete outliers just to make a hypothesis look correct?", "It manipulates data, gives false conclusions and misleads others; outliers should be removed only for valid, reported reasons."),
 S(7, "7.6", 97, "medium", "Name two ethical issues in data science.", "Privacy of personal data and informed consent; bias in data or models; manipulation or selective reporting of results."),
 S(7, "7.7", 98, "medium", "How should results of a statistical study be communicated?", "Clearly and honestly, stating hypotheses, methods, p-values and limitations, using simple language and appropriate charts for the audience."),

 # ---- Unit 8
 S(8, "8.1", 103, "easy", "How is artificial intelligence useful in daily life? Give two examples.", "Voice assistants (Siri, Google Assistant), recommendation systems on YouTube, navigation apps, face unlock, spam filters."),
 S(8, "8.1", 104, "medium", "How does blockchain ensure security and transparency in transactions?", "Transactions are stored in blocks linked by cryptographic hashes on a distributed ledger shared by many nodes; changing a block breaks the chain, and everyone can verify records."),
 S(8, "8.1", 105, "easy", "What is the Internet of Things? Give two examples.", "A network of everyday devices with sensors connected to the internet to collect and share data, e.g. smart home thermostats, smart meters, fitness bands."),
 S(8, "8.1", 107, "medium", "What is cloud computing? Name its service models.", "Delivering computing resources (storage, servers, software) over the internet on demand; IaaS, PaaS and SaaS."),
 S(8, "8.3", 111, "medium", "Suggest one way emerging technologies can help Pakistan.", "Smart agriculture with IoT sensors and AI for crop advice, telemedicine for rural areas, e-governance and digital payments."),
 S(8, "8.4", 113, "medium", "Why are policies and regulations needed for emerging technologies?", "To protect privacy and safety, prevent misuse and bias, ensure accountability and fair competition while encouraging innovation."),
 S(8, "8.4", 114, "medium", "What is meant by responsible innovation?", "Developing technology that is safe, ethical, inclusive and transparent, considering its impact on people and the environment."),
 S(8, "8.1", 105, "medium", "Give two benefits and one risk of IoT.", "Benefits: automation and efficiency, remote monitoring. Risk: security and privacy breaches of connected devices."),

 # ---- Unit 9
 S(9, "9.1", 120, "easy", "How does two-factor authentication (2FA) improve online security?", "It requires a second proof (OTP, app code, fingerprint) besides the password, so a stolen password alone cannot open the account."),
 S(9, "9.2", 123, "easy", "How can downloading suspicious software affect a computer?", "It may install malware (viruses, spyware, ransomware) that steals data, damages files, slows the system or gives hackers control."),
 S(9, "9.2", 122, "medium", "What is phishing? How can it be avoided?", "Fraudulent messages pretending to be trusted sources to steal passwords or money; avoid by checking sender and links, not sharing OTPs, and using 2FA."),
 S(9, "9.1", 119, "medium", "Give four practices for safe and responsible use of the internet.", "Use strong unique passwords, enable 2FA, keep software updated, avoid suspicious links/downloads, limit personal information shared on social media."),
 S(9, "9.1", 120, "medium", "Why is reading privacy policies important?", "They explain what personal data is collected, how it is used, stored and shared; this helps users decide and protect their privacy."),
 S(9, "9.2", 123, "medium", "Name three security tools that protect computers.", "Antivirus software, firewall, encryption tools, password managers, 2FA apps."),
 S(9, "9.4", 128, "medium", "What is e-commerce? Give two examples.", "Buying and selling goods and services online, e.g. Daraz, Amazon, online food delivery apps."),
 S(9, "9.4", 129, "medium", "How can social media be used for business promotion?", "By creating business pages, posting product content, running targeted ads, engaging customers through comments and influencers."),
 S(9, "9.4", 129, "medium", "What is freelancing? Name two platforms.", "Working independently for different clients on a project basis, often online; Fiverr, Upwork."),
]

LONG_A = [
 # ---- Unit 6 (Q7)
 L(6, "6.7", 81, "medium", "Describe model evaluation techniques and explain accuracy, precision, recall and F1-score.", "A model is evaluated on test data not used for training (train–test split, cross-validation). Using the confusion matrix (TP, TN, FP, FN): accuracy = (TP + TN)/total — overall correctness; precision = TP/(TP + FP) — reliability of positive predictions; recall = TP/(TP + FN) — ability to find actual positives; F1 = 2PR/(P + R) — balance of precision and recall, useful for imbalanced data."),
 L(6, "6.4", 75, "medium", "Explain the types of machine learning with examples.", "Supervised: labelled data; classification (spam/not spam) and regression (house price). Unsupervised: unlabelled data; clustering customers, association rules. Reinforcement: agent learns by rewards/penalties (game playing, robots, self-driving)."),
 L(6, "6.6", 77, "medium", "Explain the steps of building a machine learning model.", "Problem definition; data collection; data cleaning and preprocessing (missing values, duplicates, scaling); feature selection; splitting into training and test sets; choosing an algorithm and training; evaluating with metrics; tuning; deployment and monitoring."),
]
LONG_B = [
 L(6, "6.5", 76, "medium", "Discuss applications of machine learning in different fields.", "Healthcare: disease diagnosis from images. Finance: fraud detection, credit scoring. E-commerce: recommendations. Transport: route optimization, self-driving cars. Agriculture: crop disease detection, yield prediction. Communication: speech recognition, translation, spam filtering."),
 L(6, "6.2", 73, "medium", "What is data? Explain types of data and the role of data science in decision making.", "Data: raw facts and figures. Structured (tables), semi-structured (JSON, XML), unstructured (text, images, video); quantitative and qualitative. Data science collects, cleans, analyses and visualizes data to find patterns and make evidence-based decisions, e.g. sales forecasting, healthcare planning."),
 L(6, "6.7", 82, "medium", "A disease-screening model tested on 200 people gives TP = 50, FN = 10, FP = 20, TN = 120. Calculate accuracy, precision, recall and F1-score and comment.", "Accuracy = 170/200 = 0.85. Precision = 50/70 ≈ 0.714. Recall = 50/60 ≈ 0.833. F1 = 2(0.714)(0.833)/(1.547) ≈ 0.769. High recall means most sick people are found; lower precision means some healthy people are flagged."),
]

LONG_A += [
 # ---- Unit 7 (no long slot; for chapter tests)
 L(7, "7.4", 93, "medium", "Explain the steps of hypothesis testing with an example.", "1 State H₀ (e.g. new teaching method does not change mean score) and Hₐ (it changes the mean). 2 Choose α = 0.05. 3 Collect sample data and compute a test statistic (e.g. t-value). 4 Find the p-value. 5 If p < α reject H₀, otherwise fail to reject. 6 State the conclusion in context."),
 L(7, "7.3", 92, "medium", "Explain the null and alternative hypotheses, significance level, p-value and Type I and Type II errors.", "H₀: no effect; Hₐ: an effect. α: threshold (0.05) — probability of rejecting a true H₀. p-value: probability of results at least as extreme if H₀ were true; reject H₀ when p < α. Type I error: rejecting true H₀ (α). Type II error: not rejecting a false H₀ (β)."),
]
LONG_B += [
 L(7, "7.6", 97, "medium", "Discuss ethical issues in data science and how results should be communicated.", "Issues: privacy and consent of individuals, biased samples or algorithms, p-hacking and deleting outliers to get desired results, misleading graphs. Good practice: transparency of methods, honest reporting including non-significant results, stating limitations, clear language and appropriate visuals for the audience."),
 L(7, "7.1", 89, "medium", "What is the role of hypothesis testing in data analysis? Give two real-life examples.", "It lets analysts decide from samples whether an observed effect is real or due to chance, supporting evidence-based decisions. Examples: testing whether a new medicine lowers blood pressure; whether a website design increases sales (A/B testing); whether a teaching method improves results."),
]

LONG_A += [
 # ---- Unit 8 (Q8)
 L(8, "8.1", 103, "medium", "Explain emerging technologies: artificial intelligence, Internet of Things, cloud computing and blockchain, with one application of each.", "AI: machines performing intelligent tasks (voice assistants, medical diagnosis). IoT: connected devices with sensors (smart homes, smart agriculture). Cloud computing: on-demand storage and software over the internet (Google Drive, AWS). Blockchain: decentralized hash-linked ledger (cryptocurrency, land records, supply chains)."),
 L(8, "8.3", 111, "medium", "How can emerging technologies be used to design applications for the needs of Pakistan?", "Agriculture: IoT soil sensors, AI crop-disease detection, weather and market-price apps for farmers. Health: telemedicine and AI diagnosis for rural areas. Education: e-learning platforms in Urdu. Governance: e-services, digital payments, blockchain land records. Design must consider local language, low connectivity, low cost and privacy."),
 L(8, "8.4", 113, "medium", "Discuss the benefits and challenges of AI in society. How can policies and regulations ensure fair and responsible use of AI?", "Benefits: automation, better healthcare, personalized learning, efficiency. Challenges: job displacement, bias, privacy invasion, misinformation (deepfakes), accountability. Policies: data protection laws, transparency and explainability requirements, bias audits, human oversight, AI governance bodies, responsible-innovation guidelines."),
]
LONG_B += [
 L(8, "8.1", 107, "medium", "What is cloud computing? Explain its service models, benefits and risks.", "Delivery of computing resources over the internet on demand. IaaS (virtual machines, storage — AWS EC2), PaaS (development platforms — Google App Engine), SaaS (ready software — Gmail, Google Docs). Benefits: low cost, scalability, access anywhere, automatic backup. Risks: dependence on internet, data security and privacy, vendor lock-in."),
 L(8, "8.1", 104, "medium", "Explain blockchain technology and how it ensures security and transparency.", "A distributed ledger where transactions are grouped into blocks; each block stores the hash of the previous one, forming a chain. Copies are kept by many nodes and new blocks are added by consensus, so altering data needs changing all later blocks on most nodes. Everyone can verify records; uses: cryptocurrency, supply chain, digital identity."),
 L(8, "8.4", 114, "medium", "What is responsible innovation? Explain the principles for developing responsible technology.", "Developing technology while considering its effects on society and environment. Principles: safety and security, privacy, fairness and non-discrimination, transparency, accountability, inclusiveness and sustainability; following laws and policies, and involving stakeholders."),
]

LONG_A += [
 # ---- Unit 9 (Q9)
 L(9, "9.1", 120, "medium", "Describe how privacy and security settings on online platforms can be managed. Explain why reading privacy policies is important for data protection.", "Settings: make profile private, control who sees posts and contact details, turn off location sharing, review app permissions, enable 2FA and login alerts, use strong unique passwords, log out of shared devices. Privacy policies tell what data is collected, why, with whom it is shared and how long it is kept; reading them helps users give informed consent and avoid apps that misuse data."),
 L(9, "9.2", 122, "medium", "Explain common cyber threats and how they affect individuals and organizations.", "Malware (viruses, worms, trojans, ransomware, spyware), phishing, identity theft, hacking, denial-of-service, social engineering. Effects: loss or theft of data and money, privacy breaches, damaged reputation, downtime and legal penalties for organizations."),
 L(9, "9.4", 128, "medium", "Discuss opportunities for entrepreneurs in the digital age: e-commerce, social media marketing and freelancing.", "E-commerce platforms (Daraz, Shopify stores) let small businesses sell nationwide. Social media enables low-cost promotion, targeted ads and customer engagement. Freelancing platforms (Fiverr, Upwork) give remote work. Steps: identify market needs, make a simple business plan and budget, build online presence, use digital payments and AI tools."),
]
LONG_B += [
 L(9, "9.2", 123, "medium", "Explain security tools and techniques used to protect data, including biometric verification and secure transmission.", "Antivirus and anti-malware, firewalls, strong passwords and password managers, two-factor authentication, biometric verification (fingerprint, face), encryption of stored data, HTTPS/SSL/TLS and VPN for secure transmission, regular updates and backups."),
 L(9, "9.1", 119, "medium", "What are safe and responsible digital practices? Explain with examples.", "Using strong passwords and 2FA, not sharing personal information publicly, checking links before clicking, downloading software only from trusted sources, keeping devices updated, respecting others online (no cyberbullying), verifying information before sharing, and managing digital footprint."),
 L(9, "9.4", 128, "medium", "How can a person start a small digital business? Explain basic business planning and budgeting.", "Identify a market need and target customers; choose product/service; write a simple plan (mission, market, pricing, marketing, costs); estimate startup and running costs and expected income; set a budget; build an online store or social page; use digital payments; track sales and adjust."),
]
