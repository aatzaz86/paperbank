# -*- coding: utf-8 -*-
"""Class 11 Computer Science & Entrepreneurship (Punjab) - the book's END-OF-UNIT EXERCISE, units 5-9.
See computer11_exercise_helpers.py. Exercise pages (printed): unit 5 p. 84-85, unit 6 p. 99-100, unit 7 p. 113-114,
unit 8 p. 122-124, unit 9 p. 139-140.
Left out: MCQ 7.1 ("option typically included in common Terms of Use clauses": user obligations, privacy and data use and
termination of service are all typical clauses; key a) and MCQ 7.9 ("behaviour considered responsible digital conduct":
using secure websites, respecting online privacy and reporting suspicious activity are all responsible; key a).
Book numbering kept as printed: unit 6 short questions are numbered 1, 2, 3, 4, 6, 8, 9; unit 6 prints 9 MCQs and unit 5's
key lists only 7 answers for 8 MCQs (MCQ 5.8 answered here).
Book key errors: MCQ 5.6 key b (making data more complex is the option that is not a benefit, c); MCQ 6.8 key d (Blockchain
2.0 added smart contracts and decentralized applications, b).
ALP 1239 lists unit 6 long question 4 (serverless architectures) although that topic is live; it is marked as the list says."""
exec(open("scripts/drafts/computer11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Unit 5: Data Analytics (exercise p. 84-85)
 M(5, 1, 84, "5.3", "An example of a basic statistical model:",
   ["Linear Regression", "Neural Networks", "Decision Trees", "Support Vector Machines"], 0,
   "Linear regression fits a straight line y = a + bx; the others are machine-learning models."),
 M(5, 2, 84, "5.2", "The activity involved in experimental design in data science:",
   ["Creating visualizations", "Collecting and analyzing data systematically", "Writing code for machine learning", "Building databases"], 1,
   "Experimental design plans how data will be collected and analysed in a controlled, systematic way."),
 M(5, 3, 84, "5.5", "A commonly used tool for creating data visualizations:",
   ["MS Excel", "Python (Matplotlib)", "Tableau", "All of the above"], 3, "Excel, Matplotlib and Tableau can all make charts."),
 M(5, 4, 84, "5.3", "The meaning of the slope in a linear regression model:",
   ["The intercept of the model", "The change in the dependent variable for a unit change in the independent variable", "The error term", "The mean of the data"], 1,
   "In y = a + bx, the slope b tells how much y changes when x increases by 1."),
 M(5, 5, 84, "5.3", "An example of a real-world application of statistical models:",
   ["Predicting house prices", "Creating social media posts", "Designing websites", "Writing essays"], 0,
   "A model can predict price from size, location and other data."),
 M(5, 6, 84, "5.4", "Option not considered a benefit of data visualization:",
   ["Identifying trends and patterns", "Communicating insights effectively", "Making data more complex", "Summarizing large datasets"], 2,
   "Visualization makes data easier, not more complex (the book's key says b, which is wrong)."),
 M(5, 7, 84, "5.3", "A primary goal of K-Means Clustering:",
   ["To classify data into predefined categories", "To group data into clusters based on similarity", "To predict continuous outcomes", "To reduce the dimensionality of data"], 1,
   "K-Means puts similar data points into K groups without using labels."),
 M(5, 8, 85, "5.3", "The meaning of \"K\" in K-Means Clustering:",
   ["Number of features in the dataset", "Number of clusters to be formed", "Number of iterations required for convergence", "Number of data points in the dataset"], 1,
   "K is the number of clusters chosen before the algorithm runs."),
 S(5, 1, 85, "5.3", "What is the importance of building statistical models in real-world applications?",
   "Statistical models find patterns and relationships in data, so we can explain what is happening and predict future values, "
   "e.g. forecasting sales, predicting weather or crop yield. They help people and businesses make decisions based on evidence."),
 S(5, 2, 85, "5.3", "Name one basic statistical model used for predicting outcomes and explain its purpose.",
   "Linear regression. It fits a straight line y = a + bx between an input (independent variable x) and an output (dependent "
   "variable y), so y can be predicted for a new x, e.g. predicting house price from its size."),
 X("Short", 5, 3, "5.4", "Briefly describe two types of data visualization."),
 X("Short", 5, 4, "5.4", "How does visualizing data help in understanding descriptive statistics?"),
 L(5, 1, 85, "5.3", "Explain the role and importance of statistical models in solving real-world problems.",
   "A statistical model is a mathematical description of how variables are related, built from data.\n"
   "Role: (1) Describe - summarise large data and show relationships (e.g. study hours vs marks). (2) Predict - estimate future or unknown "
   "values (sales next month, house prices, weather). (3) Classify/group - put data into groups (e.g. K-Means groups similar customers). "
   "(4) Decide - test which option works better and support evidence-based decisions.\n"
   "Importance: reduces guesswork, saves cost and time, helps planning in business, health (predicting disease risk), agriculture "
   "(crop yield), banking (loan risk) and government (population growth). Models must be trained on good data and evaluated for "
   "accuracy before use."),
 L(5, 2, 85, "5.3", "Describe the steps involved in building a basic statistical model (e.g., linear regression). Include details on data collection, model training, and evaluation.",
   "1. Define the problem: what to predict (y) and from what (x), e.g. house price from area.\n"
   "2. Data collection: gather relevant, reliable data (surveys, records, sensors); enough samples.\n"
   "3. Data preparation: clean errors and duplicates, handle missing values, convert to numbers, split into training and testing sets.\n"
   "4. Choose the model: linear regression y = a + bx (a = intercept, b = slope).\n"
   "5. Train the model: use the training data to find a and b that give the least error (least squares).\n"
   "6. Evaluate: test on unseen data; measure error (e.g. mean squared error) or R² to see how well the line fits.\n"
   "7. Use and improve: predict new values, monitor results and retrain with new data."),
 X("Long", 5, 3, "5.4", "Discuss the types of data visualizations and their uses."),
 X("Long", 5, 4, "5.2", "Explain the data collection methods."),
 X("Long", 5, 5, "5.1", "Discuss measures of central tendency with examples."),

 # ---- Unit 6: Emerging Technologies (exercise p. 99-100)
 M(6, 1, 99, "6.6", "The main benefit of edge computing:",
   ["Lower cost", "Reduced latency", "Increased complexity", "Enhanced security"], 1,
   "Data is processed near its source, so responses are faster (less delay)."),
 M(6, 2, 99, "6.2", "A cloud deployment model with resources shared among multiple organizations with common concerns:",
   ["Public Cloud", "Private Cloud", "Community Cloud", "Hybrid Cloud"], 2,
   "A community cloud is shared by organizations with similar needs, e.g. hospitals."),
 M(6, 3, 99, "6.4", "The advantage of using a distributed ledger in blockchain technology:",
   ["Centralized control for quick decision-making", "Easy alteration of transaction histories", "Enhanced transparency and security through decentralized verification", "Lower computational requirements"], 2,
   "Every participant keeps a copy and verifies records, so the ledger is transparent and hard to tamper with."),
 X("MCQ", 6, 4, "6.2", "A cloud deployment model combining public and private cloud features is:"),
 M(6, 5, 99, "6.4", "The purpose of a distributed ledger in blockchain:",
   ["Central authority management", "Secure and transparent data sharing among multiple participants", "Fewer participants required", "Data visibility only to central authority"], 1,
   "The shared ledger lets many participants see and trust the same records."),
 M(6, 6, 99, "6.2", "A cloud service offering a platform for developing, running, and managing applications without managing infrastructure:",
   ["Infrastructure as a Service (IaaS)", "Platform as a Service (PaaS)", "Software as a Service (SaaS)", "Data as a Service (DaaS)"], 1,
   "PaaS gives developers a ready platform, e.g. Google App Engine."),
 M(6, 7, 99, "6.6", "The service model enabling application deployment without server management:",
   ["Infrastructure as a Service (IaaS)", "Platform as a Service (PaaS)", "Software as a Service (SaaS)", "Serverless Architecture"], 3,
   "In serverless computing the provider runs and scales the servers; developers only deploy code."),
 M(6, 8, 99, "6.5", "The feature introduced in Blockchain 2.0 beyond cryptocurrency:",
   ["Enhanced mining techniques", "Decentralized applications and smart contracts", "Better graphics", "Faster internet speeds"], 1,
   "Blockchain 2.0 (e.g. Ethereum) added smart contracts and dApps (the book's key says d, which is wrong)."),
 M(6, 9, 100, "6.6", "The primary advantage of serverless architectures:",
   ["Cost savings", "Constant server management", "Increased hardware needs", "Manual scaling"], 0,
   "You pay only for the time your code runs and do not manage servers."),
 S(6, 1, 100, "6.4", "Analyze the role of Peer-to-Peer Networks in Blockchain. How do they function and why are they essential?",
   "In a blockchain, every computer (node) is connected directly to others without a central server. Each node keeps a copy of the "
   "ledger, shares new transactions and blocks with its peers and helps verify them by consensus. This makes the system "
   "decentralized, transparent and hard to tamper with, and there is no single point of failure.", "medium"),
 S(6, 2, 100, "6.4", "Describe the concept of immutability in blockchain. Why is it a critical feature?",
   "Immutability means that once a block is added, its data cannot be changed or deleted. Each block stores the hash of the previous "
   "block, so changing one block breaks the whole chain and the other nodes reject it. This keeps records trustworthy and prevents "
   "fraud, e.g. in payments or land records."),
 X("Short", 6, 3, "6.6", "What is edge computing and how does it benefit data processing?"),
 X("Short", 6, 4, "6.6", "Describe the concept of serverless architecture."),
 X("Short", 6, 6, "6.6", "What advantages do serverless architectures offer to developers?"),
 X("Short", 6, 8, "6.6", "How does edge computing improve the efficiency of autonomous vehicles?"),
 X("Short", 6, 9, "6.2", "Differentiate between elasticity and on-demand access in cloud computing."),
 X("Long", 6, 1, "6.2", "Define cloud deployment models and assess the differences among them."),
 X("Long", 6, 2, "6.2", "Classify the types of cloud services and compare them."),
 X("Long", 6, 3, "6.6", "Discuss the advancements and benefits of edge computing in modern technology."),
 L(6, 4, 100, "6.6", "Explain the concept of serverless architectures and their impact on application development.",
   "Serverless architecture (Function as a Service) is a cloud model in which developers write small functions and the cloud provider "
   "(e.g. AWS Lambda, Azure Functions, Google Cloud Functions) runs them automatically when an event happens. Servers still exist, but the "
   "provider manages, scales and maintains them.\n"
   "Impact on development: (1) no server setup or maintenance, so developers focus on code and features; (2) automatic scaling up and down "
   "with demand; (3) pay only for the time code runs, lowering cost; (4) faster development and deployment of apps and updates; "
   "(5) event-driven design, e.g. resizing an image when it is uploaded.\n"
   "Limitations: cold-start delay, less control over the environment, time limits on functions and dependence on one provider."),
 X("Long", 6, 5, "6.2", "Describe cloud deployment models with examples."),

 # ---- Unit 7: Legal and Ethical Aspects of Computing System (exercise p. 113-114)
 M(7, 2, 113, "7.1", "The purpose of the \"Limitations of Liability\" clause in Terms of Use:",
   ["Ensures full company responsibility", "Limits company's liability", "Provides user rights for damages", "Guarantees constant service availability"], 1,
   "It limits what the company must pay if something goes wrong with the service."),
 X("MCQ", 7, 3, "7.2", "The type of harmful software that secretly monitors user activity is:"),
 X("MCQ", 7, 4, "7.2", "A threat that redirects users to fake websites without their knowledge is:"),
 M(7, 5, 113, "7.3", "The impact of the digital divide on education:",
   ["Improves learning for all", "No educational impact", "Creates inequality in digital resource access", "Replaces traditional teaching methods"], 2,
   "Students without devices or internet fall behind those who have them."),
 M(7, 6, 113, "7.5", "The reason for understanding bias during information evaluation:",
   ["Ignoring other viewpoints", "Recognizing the source's agenda", "Validating all sources equally", "Avoiding evaluation altogether"], 1,
   "Knowing a source's bias shows what it wants you to believe."),
 M(7, 7, 113, "7.4", "The positive societal impact of computing systems:",
   ["Spread of misinformation", "Improved information accessibility", "Heightened privacy concerns", "Widened technology gap"], 1,
   "Computers and the internet make information easy to reach; the other options are negative impacts."),
 M(7, 8, 113, "7.5", "The practice considered ethical when using information:",
   ["Copying content without permission", "Respecting copyright and avoiding plagiarism", "Ignoring source attribution", "Using unverified information"], 1,
   "Ethical use means giving credit and respecting the owner's rights."),
 X("Short", 7, 1, "7.1", "Why is it important for users to understand the Terms of Use?"),
 X("Short", 7, 2, "7.2", "Differentiate between phishing and pharming."),
 S(7, 3, 114, "7.3", "Identify two impacts of the digital divide on social and civic participation.",
   "1. People without internet or digital skills cannot use online government services, e-banking or job portals, so they miss "
   "opportunities. 2. They take less part in public discussion and civic life, e.g. online petitions, news and social media, so their "
   "voices are not heard and inequality grows."),
 X("Short", 7, 4, "7.5", "What are the key steps in evaluating information sources?"),
 X("Short", 7, 5, "7.5", "How does responsible data sharing contribute to ethical use of information?"),
 X("Long", 7, 1, "7.1", "Explain the common clauses found in Terms of Use and how they protect both the service provider and the user."),
 L(7, 2, 114, "7.3", "Explain the concept of bridging the digital divide and discuss the roles of government initiatives in addressing this issue. Provide relevant examples from Pakistan.",
   "The digital divide is the gap between people who have access to computers, the internet and digital skills and those who do not (e.g. "
   "urban vs rural, rich vs poor, men vs women). Bridging it means giving everyone affordable access, devices and the skills to use them.\n"
   "Role of government: build internet infrastructure in remote areas, make devices and data affordable, train people in digital skills, "
   "put public services online and make policies for inclusion.\n"
   "Examples from Pakistan: Digital Pakistan programme; Universal Service Fund (USF) projects bringing broadband and mobile coverage to "
   "rural areas; Prime Minister's Laptop Scheme for students; DigiSkills.pk free online freelancing courses; e-Rozgaar centres in Punjab; "
   "Punjab IT Board's e-Khidmat centres and online services; National Freelance Training Programme. These increase access, skills and "
   "income, reducing the divide."),
 X("Long", 7, 3, "7.5", "Explain how critical thinking skills contribute to responsible information utilization. Give real-life examples."),
 X("Long", 7, 4, "7.5", "Discuss the importance of collaborative problem solving in a digital environment. How can human-machine collaboration enhance it?"),

 # ---- Unit 8: Online Research and Digital Literacy (exercise p. 122-124)
 M(8, 1, 122, "8.1", "The key component of digital literacy:",
   ["Writing poetry", "Understanding agricultural methods", "Using digital tools effectively", "Practicing public speaking"], 2,
   "Digital literacy is the ability to use digital tools to find, evaluate and share information."),
 X("MCQ", 8, 2, "8.2", "The Boolean operator used to exclude a term from search results is:"),
 M(8, 3, 122, "8.1", "The essential skill for evaluating online sources:",
   ["Guessing the source's credibility", "Knowing the content creator's name", "Checking if content is from a trusted entity", "Reading the content multiple times"], 2,
   "Check whether the author or website is reliable and trustworthy."),
 M(8, 4, 122, "8.1", "Importance of being specific when formulating a research question:",
   ["To ensure it covers a wide range of topics", "To clearly define what you want to find and avoid vagueness", "To include as much information as possible", "To make the research more generalizable"], 1,
   "A specific question keeps the research focused."),
 M(8, 5, 122, "8.2", "The meaning of \"peer-reviewed\" article:",
   ["Edited by a single expert", "Published in a magazine", "Reviewed by other experts in the field", "Freely available online"], 2,
   "Experts in the same field check the article before it is published."),
 M(8, 6, 122, "8.2", "The key purpose of online libraries:",
   ["Providing access to entertainment", "Offering a variety of academic resources", "Promoting social media interaction", "Selling digital books and materials"], 1,
   "Online libraries give access to books, journals and other study material."),
 M(8, 7, 123, "8.3", "An essential component of ethical research:",
   ["Collecting data regardless of participant privacy", "Avoiding plagiarism and giving proper credit", "Publishing only positive results", "Ignoring consent if research is important"], 1,
   "Ethical research credits others' work and respects participants."),
 M(8, 8, 123, "8.3", "The research ethics principle focused on honesty in reporting findings:",
   ["Confidentiality", "Integrity", "Informed Consent", "Avoiding Bias"], 1,
   "Integrity means reporting results honestly without changing them."),
 X("MCQ", 8, 9, "8.4", "Which of the following does not fall under intellectual property?"),
 M(8, 10, 123, "8.4", "Way for a company to protect a trade secret:",
   ["Register it with the IPO", "Apply for a trademark", "Keep it confidential and use legal agreements", "Publish it in a journal"], 2,
   "Trade secrets are not registered; they are kept secret with non-disclosure agreements."),
 X("Short", 8, 1, "8.1", "How can one ensure the reliability of information found in online research?"),
 X("Short", 8, 2, "8.1", "Why is it important to evaluate the reliability of online sources?"),
 X("Short", 8, 3, "8.2", "Why should specific keywords be used when searching online?"),
 X("Short", 8, 4, "8.4", "Describe the purpose of a trademark."),
 X("Short", 8, 5, "8.4", "How does copyright differ from patent protection?"),
 X("Long", 8, 1, "8.1", "Discuss the different types of online research and their purposes with examples."),
 X("Long", 8, 2, "8.1", "Explain digital literacy and its key components. How does it help in effective use of digital tools?"),
 L(8, 3, 124, "8.1", "Explain the process of developing a clear and focused research question. Illustrate your answer with examples of well-formulated and poorly-formulated research questions.",
   "Steps: (1) Choose a broad topic of interest. (2) Do preliminary reading to learn what is known and find a gap. (3) Narrow the topic to "
   "one aspect, group, place and time. (4) Write the question so it is clear, specific, researchable (data can be found) and not answerable "
   "with a simple yes/no. (5) Check and refine it: is it too broad, too narrow or biased?\n"
   "Poorly formulated: 'Is social media bad?' (vague, yes/no, no group or measure); 'What about technology in schools?' (too broad).\n"
   "Well formulated: 'How does daily time spent on social media affect the sleep hours of Class 11 students in Lahore?'; 'What effect does "
   "using online quizzes have on the mathematics test scores of Grade 9 students in a semester?'\n"
   "A good question guides what data to collect, which sources to search and how to analyse the results."),
 L(8, 4, 124, "8.3", "Discuss the importance of research ethics in maintaining the credibility and reliability of research findings. Explain how unethical practices could affect the research community and society.",
   "Research ethics are moral principles for conducting research: honesty/integrity, informed consent, confidentiality, avoiding "
   "plagiarism, avoiding bias and accountability.\n"
   "Importance: honest data and methods make findings credible and reliable; others can repeat and trust the results; participants are "
   "protected; proper credit respects other researchers' work.\n"
   "Effects of unethical practices (fabricating or falsifying data, plagiarism, hiding negative results, ignoring consent): (1) false "
   "findings mislead other researchers, wasting time and money; (2) loss of trust in science and institutions; (3) harm to society, e.g. "
   "unsafe medicines or wrong policies based on fake results; (4) harm or privacy loss for participants; (5) penalties for the researcher "
   "such as retracted papers, loss of job or degree, and legal action."),
 X("Long", 8, 5, "8.4", "What is intellectual property? Explain its types with examples."),

 # ---- Unit 9: Entrepreneurship in Digital Age (exercise p. 139-140)
 X("MCQ", 9, 1, "9.8", "The primary goal of entrepreneurship is:"),
 M(9, 2, 139, "9.1", "A principle of Design Thinking is:",
   ["Focusing on profits", "Human-centered approach", "Minimizing risks", "Emphasizing short-term gains"], 1,
   "Design thinking starts from the needs of the people who will use the solution."),
 M(9, 3, 139, "9.2", "The first step in creating a business plan involves:",
   ["Financial forecasting", "Market analysis", "Defining the business idea", "Setting sales targets"], 2,
   "You must first be clear about the business idea before analysing the market or money."),
 X("MCQ", 9, 4, "9.1", "A technique commonly used in the ideate stage of design thinking is:"),
 M(9, 5, 139, "9.3", "The purpose of collecting market insights is:",
   ["To set product prices", "To understand customer needs and market trends", "To calculate taxes", "To manage inventory"], 1,
   "Market insights show what customers want and how the market is changing."),
 M(9, 6, 139, "9.3", "A successful business pitch should be:",
   ["Long and detailed", "Clear and persuasive", "Focused on personal achievements", "Directed only at investors"], 1,
   "A pitch must explain the idea quickly and convince the listener."),
 M(9, 7, 139, "9.4", "A key component of effective marketing is:",
   ["High pricing", "Strong brand identity", "Random advertising", "Reducing production costs"], 1,
   "A strong brand makes customers recognise and trust the business."),
 M(9, 8, 140, "9.5", "Financial concepts for business help entrepreneurs to:",
   ["Avoid paying taxes", "Manage resources and plan for growth", "Increase spending", "Compete with larger companies"], 1,
   "Budgeting, cash flow and profit/loss help manage money and plan growth."),
 M(9, 9, 140, "9.6", "A crucial skill for storytelling in business is:",
   ["Technical expertise", "Emotional connection", "Physical strength", "High financial investment"], 1,
   "A good business story connects with the feelings of customers."),
 M(9, 10, 140, "9.8", "Innovation in business focuses on:",
   ["Inventing new technologies", "Improving existing products and processes", "Reducing operational costs", "Increasing production speed"], 1,
   "Innovation means putting new ideas into practice to make products and processes better."),
 X("Short", 9, 1, "9.8", "Briefly define entrepreneurship."),
 X("Short", 9, 2, "9.1", "What is the main focus of design thinking?"),
 X("Short", 9, 3, "9.2", "List the key steps (parts) involved in creating a business plan."),
 X("Short", 9, 4, "9.3", "Why is market research important for a new business?"),
 X("Short", 9, 5, "9.3", "Explain the importance of a business pitch."),
 X("Short", 9, 6, "9.6", "How can storytelling benefit a business?"),
 S(9, 7, 140, "9.5", "Describe one financial concept that is important for business.",
   "Cash flow: the money coming into and going out of a business over a period. Positive cash flow means the business can pay its "
   "bills, salaries and suppliers on time; tracking it helps avoid running out of money even when the business is making a profit."),
 X("Short", 9, 8, "9.7", "Why is collaboration important in the entrepreneurial process?"),
 X("Long", 9, 1, "9.1", "Discuss the importance of design thinking in developing business solutions."),
 X("Long", 9, 2, "9.2", "Explain the process of creating a business plan and why each step is important."),
 X("Long", 9, 3, "9.3", "How does market insight influence business decisions? Give examples."),
 X("Long", 9, 4, "9.4", "What are the essential components of a marketing and sales strategy? How can they be tailored for different markets?"),
 X("Long", 9, 5, "9.6", "Discuss the role of communication and storytelling in building a brand and connecting with customers."),
]

globals().update(split(ITEMS))
