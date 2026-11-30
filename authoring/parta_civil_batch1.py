"""Part A (A1) questions for syllabus items missing from the Section Officer bank.

Civil Paper I syllabus 1.1-1.16: Constitution Parts 1-5 and Schedules, three-tier governance,
Civil Service Act/Regulation, functional scope of public service, Public Service Charter,
public policy, fundamentals of management, planning/budgeting/accounting, current periodic plan,
natural resources and demography of Nepal.

Compile: python authoring/parta_civil_batch1.py
Row format: (topic, question, correct, wrong1, wrong2, wrong3, explanation[, format])
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from qlib import CONTENT, dump_json, make_q  # noqa: E402

S12 = ["I only", "II only", "Both I and II", "Neither I nor II"]


def st(topic, s1, s2, ans, expl):
    q = f"Consider the following statements:\nI. {s1}\nII. {s2}\nWhich of the statements given above is/are correct?"
    return (topic, q, ans, *[x for x in S12 if x != ans], expl, "statements")


ROWS = [
# ---- Constitution of Nepal, Parts 1-5 and Schedules (syllabus 1.8)
("Constitution (Parts 1–5)", "The Constitution of Nepal was promulgated on:", "3 Asoj 2072 BS", "15 Jestha 2065 BS", "7 Falgun 2007 BS", "1 Magh 2072 BS", "The Constitution of Nepal was promulgated by the second Constituent Assembly on 3 Asoj 2072 (20 September 2015)."),
("Constitution (Parts 1–5)", "Part 3 of the Constitution of Nepal deals with:", "Fundamental Rights and Duties", "Citizenship", "Directive Principles, Policies and Obligations of the State", "Structure of State and Distribution of State Power", "Part 1 Preliminary, Part 2 Citizenship, Part 3 Fundamental Rights and Duties (Art. 16–48), Part 4 Directive Principles, Policies and Obligations (Art. 49–55), Part 5 Structure of State and Distribution of State Power (Art. 56–60)."),
("Constitution (Parts 1–5)", "Which Part of the Constitution of Nepal deals with the structure of the State and distribution of State power?", "Part 5", "Part 4", "Part 3", "Part 6", "Part 5 (Articles 56–60) sets up the federation, provinces and local levels and the distribution of state power and revenue."),
("Constitution (Parts 1–5)", "How many fundamental rights are listed in the Constitution of Nepal (Articles 16 to 46)?", "31", "28", "35", "26", "Articles 16–46 list 31 fundamental rights. Article 47 deals with their implementation and Article 48 with duties of citizens."),
("Constitution (Parts 1–5)", "The right to a clean environment is guaranteed by which Article of the Constitution of Nepal?", "Article 30", "Article 27", "Article 35", "Article 51", "Art. 30: right to clean environment. Art. 27: right to information. Art. 35: right to health. Art. 51: policies of the State."),
("Constitution (Parts 1–5)", "The right to information is a fundamental right under:", "Article 27", "Article 19", "Article 30", "Article 17", "Art. 27: every citizen has the right to demand and receive information on matters of public interest. Art. 19 is the right to communication."),
("Constitution (Parts 1–5)", "According to Article 7 of the Constitution, the official language of Nepal is:", "Nepali language in Devanagari script", "all mother tongues spoken in Nepal", "Nepali and English", "Nepali and Maithili", "Art. 7(1): Nepali in Devanagari script is the official language. A province may adopt one or more additional languages spoken by a majority in it."),
("Constitution (Parts 1–5)", "The duties of citizens are provided in:", "Article 48", "Article 47", "Article 46", "Article 50", "Art. 48: duties of citizens, including safeguarding nationality and sovereignty, abiding by the Constitution and law, and protecting public property."),
("Constitution (Parts 1–5)", "The national flower and the national bird of Nepal, as per Article 9, are respectively:", "rhododendron and Danfe (Impeyan pheasant)", "lotus and peacock", "rhododendron and peacock", "lotus and Danfe", "Art. 9: national flower rhododendron (lali gurans), national colour crimson, national animal cow, national bird Danfe."),
("Constitution (Parts 1–5)", "Article 56 of the Constitution provides that the main structure of the Federal Democratic Republic of Nepal shall be of:", "three levels: Federation, Province and Local level", "two levels: Federation and Province", "four levels including districts", "Federation and local level only", "Art. 56(1): three levels. The local level comprises villages, municipalities and the district assembly."),
("Schedules", "Schedule 5 of the Constitution of Nepal lists:", "the powers of the Federation", "the powers of the Provinces", "the concurrent powers of the Federation and Provinces", "the powers of the local level", "Schedule 5 federal, 6 provincial, 7 concurrent federal–provincial, 8 local, 9 concurrent of all three levels."),
("Schedules", "The concurrent powers of the Federation, Province and Local level are listed in:", "Schedule 9", "Schedule 7", "Schedule 8", "Schedule 6", "Schedule 9 lists powers shared by all three levels. Schedule 7 is federal–provincial concurrent."),
("Schedules", "Schedule 8 of the Constitution of Nepal lists:", "the powers of the local level", "the powers of the Federation", "the national anthem", "the provinces and their districts", "Schedule 8: local level powers (e.g. local roads, basic and secondary education, water supply, local taxes)."),
("Schedules", "The list of provinces and the districts within them is given in:", "Schedule 4", "Schedule 1", "Schedule 3", "Schedule 6", "Schedule 1 national flag, 2 national anthem, 3 coat of arms, 4 provinces and districts."),
("Schedules", "Match the Schedule of the Constitution with its content: (P) Schedule 1 (Q) Schedule 2 (R) Schedule 3. 1. Coat of arms 2. National flag 3. National anthem", "P-2, Q-3, R-1", "P-1, Q-2, R-3", "P-3, Q-1, R-2", "P-2, Q-1, R-3", "Schedule 1: national flag (with method of drawing); Schedule 2: national anthem; Schedule 3: coat of arms.", "match"),
st("Constitution (Parts 1–5)", "Nepal is declared a secular state in Article 4 of the Constitution.", "The Directive Principles of the State in Part 4 are enforceable in any court.", "I only", "Art. 4 describes Nepal as an independent, indivisible, sovereign, secular, inclusive, democratic, socialism-oriented federal democratic republican state. Art. 55: matters in Part 4 shall not be questioned in any court."),
# ---- Governance system (1.9)
("Federal governance", "The number of local levels in Nepal is:", "753", "744", "761", "77", "753 local levels: 6 metropolitan cities, 11 sub-metropolitan cities, 276 municipalities and 460 rural municipalities. There are 77 districts."),
("Federal governance", "The number of rural municipalities (gaunpalika) in Nepal is:", "460", "276", "293", "481", "753 local levels = 6 metropolitan + 11 sub-metropolitan + 276 municipalities + 460 rural municipalities."),
("Federal governance", "The House of Representatives of Nepal has 275 members, of whom ___ are elected by the first-past-the-post system.", "165", "110", "175", "140", "165 FPTP + 110 proportional representation = 275."),
("Federal governance", "The National Assembly of Nepal consists of:", "59 members: 56 elected and 3 nominated by the President", "60 members, all elected", "59 members, all nominated", "56 members elected by provincial assemblies only", "Each of the 7 provinces elects 8 (incl. 3 women, 1 Dalit, 1 person with disability or minority) = 56; 3 are nominated by the President on the Government's recommendation."),
("Federal governance", "The chief executive of a District Coordination Committee is the:", "Chief of the District Coordination Committee elected by the District Assembly", "Chief District Officer", "Mayor of the largest municipality", "Provincial Chief Minister", "The District Assembly elects the DCC chief. The CDO is a federal civil servant responsible mainly for law and order."),
# ---- Civil Service Act and Regulation (1.10)
("Civil Service Act", "The Civil Service Act and Civil Service Regulation currently governing Nepal's federal civil service are respectively of the years:", "2049 BS and 2050 BS", "2063 BS and 2064 BS", "2055 BS and 2056 BS", "2074 BS and 2075 BS", "Civil Service Act 2049 (1993) and Civil Service Regulation 2050 (1993), as amended."),
("Civil Service Act", "The compulsory retirement age of a civil servant in Nepal under the Civil Service Act is:", "58 years", "60 years", "55 years", "63 years", "Civil servants retire at 58. (Judges and some constitutional positions have different ages.)"),
("Civil Service Act", "Under the Civil Service Act, a civil servant becomes eligible for pension after a minimum service of:", "20 years", "15 years", "25 years", "10 years", "Pension is available after 20 years of service; a gratuity applies to service of 5 years or more but less than 20 years."),
("Civil Service Act", "The difference between 'removal' and 'dismissal' from service as departmental punishments is that:", "dismissal disqualifies the person from future government service, while removal does not", "removal disqualifies the person from future government service, while dismissal does not", "both disqualify the person from future government service", "neither affects future eligibility", "Both are special punishments. Removal from service: not disqualified for future appointment. Dismissal: generally disqualified."),
("Civil Service Act", "Which of the following is a special (not ordinary) departmental punishment under the Civil Service Act?", "Removal from service without disqualification for future government service", "Censure", "Withholding of grade increment", "Withholding of promotion", "Ordinary punishments: censure, withholding of promotion or grade increment for a period. Special: removal or dismissal from service."),
("Civil Service Act", "Civil service posts in Nepal are classified as:", "gazetted, non-gazetted and classless", "permanent and contract only", "technical and administrative only", "federal and provincial only", "Gazetted (special, first, second, third class), non-gazetted (first to fifth class) and classless posts."),
("Civil Service Act", "Under the Civil Service Regulation, the annual sick leave entitlement of a civil servant is:", "12 days", "6 days", "15 days", "30 days", "Sick leave 12 days per year (cumulative). Casual leave 6 days and festival leave 6 days per year."),
("Civil Service Act", "Casual leave and festival leave available to a civil servant per year are respectively:", "6 days and 6 days", "12 days and 6 days", "6 days and 12 days", "10 days and 5 days", "Casual leave: 6 days. Festival leave: 6 days. Neither can be accumulated."),
("Public Service Commission", "Which constitutional body conducts examinations for appointment to the civil service of Nepal?", "Public Service Commission", "Ministry of Federal Affairs and General Administration", "Commission for the Investigation of Abuse of Authority", "National Vigilance Centre", "The PSC is a constitutional body that conducts examinations and gives consent on civil service appointments and departmental action."),
# ---- Functional scope, Public Service Charter, good governance (1.11, 1.12)
("Public Service Charter", "A Public Service (Citizen) Charter displayed in a government office should mainly contain:", "services provided, required documents, fees, time taken and the responsible officer, plus how to complain", "the office's annual budget only", "the personal details of all staff", "the political programme of the government", "The charter tells service seekers what to expect, so they can hold the office accountable."),
("Public Service Charter", "The legal requirement for government offices to display a citizen charter in Nepal comes from the:", "Good Governance (Management and Operation) Act, 2064", "Civil Service Act, 2049", "Right to Information Act, 2064", "Local Government Operation Act, 2074", "The Good Governance Act 2064 requires every public office to display a citizen charter (nagarik badapatra) with service details."),
("Good governance", "Under the Right to Information Act 2064, the information officer must normally provide requested information:", "immediately, or within 15 days at the latest", "within 30 days", "within 7 working days only", "within 3 months", "Information should be given immediately or within 15 days. The National Information Commission hears appeals."),
("Good governance", "Which of the following is NOT generally considered a characteristic of good governance?", "Secrecy in decision-making", "Accountability", "Transparency", "Rule of law", "Good governance stresses participation, rule of law, transparency, responsiveness, equity, effectiveness and accountability.", "odd"),
("Public service delivery", "Delivering public services through a single location where several agencies provide services together is called:", "one-door (one-stop) service", "outsourcing", "privatisation", "decentralisation", "One-stop shops reduce the time and cost for citizens by co-locating services."),
# ---- Public policy (1.13)
("Public policy", "The correct sequence of the public policy cycle is:", "agenda setting → formulation → adoption → implementation → evaluation", "formulation → agenda setting → evaluation → implementation → adoption", "implementation → formulation → adoption → evaluation → agenda setting", "adoption → agenda setting → implementation → formulation → evaluation", "A problem first gets onto the agenda, then options are formulated, one is adopted, implemented, and finally evaluated (feeding back into the agenda).", "order"),
("Public policy", "Public policy is best described as:", "a course of action or inaction chosen by public authorities to address a public problem", "a law passed by parliament only", "the budget speech of the finance minister", "the manifesto of a political party", "Policies may be expressed through laws, plans, programmes and budgets, but are broader than any single instrument."),
# ---- Fundamentals of management (1.14)
("Management", "The acronym POSDCORB, describing the functions of an executive, was coined by:", "Luther Gulick", "Henri Fayol", "F. W. Taylor", "Max Weber", "POSDCORB: Planning, Organising, Staffing, Directing, Co-ordinating, Reporting, Budgeting (Gulick and Urwick, 1937)."),
("Management", "The '14 principles of management' were given by:", "Henri Fayol", "F. W. Taylor", "Elton Mayo", "Peter Drucker", "Fayol, father of administrative (modern) management theory, gave 14 principles including unity of command and scalar chain."),
("Management", "F. W. Taylor is known as the father of:", "scientific management", "human relations theory", "bureaucratic theory", "management by objectives", "Taylor (time-and-motion study, standardisation). Human relations: Elton Mayo. Bureaucracy: Max Weber. MBO: Peter Drucker."),
("Management", "The Hawthorne experiments, which led to the human relations approach to management, were conducted by:", "Elton Mayo", "Abraham Maslow", "Douglas McGregor", "Max Weber", "The Hawthorne studies (1924–32) showed social and psychological factors affect productivity."),
("Management", "The principle that an employee should receive orders from only one superior is called:", "unity of command", "unity of direction", "span of control", "scalar chain", "Unity of command: one boss. Unity of direction: one head and one plan for a group of activities with the same objective."),
("Management", "Theory X and Theory Y of motivation were proposed by:", "Douglas McGregor", "Frederick Herzberg", "Abraham Maslow", "David McClelland", "McGregor: Theory X assumes people dislike work; Theory Y assumes people seek responsibility."),
("Management", "In Herzberg's two-factor theory, salary and working conditions are classified as:", "hygiene factors", "motivators", "self-actualisation needs", "esteem needs", "Hygiene factors prevent dissatisfaction. Motivators (achievement, recognition, responsibility) create satisfaction."),
("Management", "The highest level in Maslow's hierarchy of needs is:", "self-actualisation", "esteem", "safety", "social (belonging)", "Physiological → safety → social → esteem → self-actualisation."),
("Management", "The ideal-type bureaucracy model emphasising hierarchy, written rules and impersonality was developed by:", "Max Weber", "Woodrow Wilson", "Henri Fayol", "Chester Barnard", "Weber's legal-rational bureaucracy. Woodrow Wilson is associated with the politics–administration dichotomy."),
("Management", "Management by Objectives (MBO) was popularised by:", "Peter Drucker", "Henri Fayol", "Elton Mayo", "Luther Gulick", "Drucker, The Practice of Management (1954): superiors and subordinates jointly set objectives and review performance."),
("Management", "Span of control refers to:", "the number of subordinates a manager can effectively supervise", "the area covered by an office", "the duration of a project", "the levels of hierarchy in an organisation", "A narrow span creates a tall structure; a wide span creates a flat structure."),
# ---- Planning, budgeting and accounting (1.15) and periodic plan (1.5)
("Budgeting", "The fiscal year of the Government of Nepal begins on:", "1 Shrawan", "1 Baisakh", "1 Magh", "1 Asoj", "The fiscal year runs from 1 Shrawan to the end of Asar."),
("Budgeting", "As per the Constitution of Nepal, the federal Finance Minister presents the annual estimates of revenue and expenditure in the Federal Parliament on:", "15 Jestha", "1 Shrawan", "15 Asar", "1 Baisakh", "Article 119(3) fixes 15 Jestha for presenting the federal budget."),
("Budgeting", "All revenues received by the Government of Nepal, loans raised and repayments received are credited to the:", "Consolidated Fund", "Contingency Fund", "Provincial Fund", "Disaster Management Fund", "The Consolidated Fund holds all government revenue. Spending from it requires an Act of Parliament (except charged expenditure)."),
("Budgeting", "Zero-based budgeting means:", "every programme must be justified afresh from zero each budget cycle", "allocating zero budget to new programmes", "the previous year's budget is increased by a fixed percentage", "budget is prepared only for capital expenditure", "ZBB (Peter Pyhrr) contrasts with incremental budgeting, which starts from last year's allocation."),
("Budgeting", "The Medium-Term Expenditure Framework (MTEF) in Nepal covers a period of:", "three years", "one year", "five years", "ten years", "MTEF links annual budgets to plan priorities over a rolling three-year horizon."),
("Accounting and audit", "The final audit of government offices in Nepal is carried out by the:", "Office of the Auditor General", "Financial Comptroller General Office", "Ministry of Finance", "Public Accounts Committee", "The Auditor General (a constitutional body) conducts the final audit. FCGO handles treasury and accounts. The Public Accounts Committee of the House examines the audit report."),
("Accounting and audit", "Treasury management and preparation of the consolidated financial statement of the federal government are the responsibility of the:", "Financial Comptroller General Office (FCGO)", "Office of the Auditor General", "Nepal Rastra Bank", "National Planning Commission", "FCGO operates the Treasury Single Account and prepares the consolidated financial statement."),
("Accounting and audit", "The Act governing financial procedure and fiscal responsibility of the federal government is the:", "Financial Procedures and Fiscal Responsibility Act, 2076", "Financial Administration Act, 2055", "Public Procurement Act, 2063", "Good Governance Act, 2064", "FPFRA 2076 (2019) replaced the Financial Procedures Act 2055."),
("Fiscal federalism", "The constitutional body that recommends the distribution of revenue among the Federation, Provinces and Local levels is the:", "National Natural Resources and Fiscal Commission", "National Planning Commission", "Ministry of Finance", "Election Commission", "NNRFC recommends fiscal equalisation grants and the sharing of natural resource revenue."),
("Periodic plan", "The National Planning Commission of Nepal is chaired by the:", "Prime Minister", "Finance Minister", "President", "Vice-Chairperson appointed from experts", "The PM is ex-officio chair; a full-time Vice-Chairperson leads its day-to-day work."),
("Periodic plan", "Nepal's first five-year periodic plan began in:", "2013 BS", "2007 BS", "2017 BS", "2026 BS", "The First Plan (2013–2018 BS / 1956–61) began planned development in Nepal."),
("Periodic plan", "The Sixteenth Periodic Plan of Nepal covers the fiscal years:", "2081/82 to 2085/86", "2076/77 to 2080/81", "2080/81 to 2084/85", "2082/83 to 2086/87", "The 15th Plan ran from 2076/77 to 2080/81; the 16th Plan covers 2081/82–2085/86."),
("Periodic plan", "The long-term national vision guiding Nepal's recent periodic plans is:", "Prosperous Nepal, Happy Nepali", "Digital Nepal for All", "Clean Nepal, Green Nepal", "Nepal: A Developed Country by 2030", "'Samriddha Nepal, Sukhi Nepali' is the long-term (25-year) national aspiration adopted with the 15th Plan."),
# ---- Natural resources, geography, demography (1.1-1.3)
("Natural resources", "The theoretical hydropower potential of Nepal commonly quoted is about:", "83,000 MW", "42,000 MW", "8,300 MW", "200,000 MW", "About 83,000 MW theoretical, of which roughly 42,000 MW is considered economically feasible (Hari Man Shrestha's estimate)."),
("Natural resources", "Which of the following is NOT one of the four major snow-fed river systems of Nepal?", "Bagmati", "Koshi", "Gandaki", "Karnali", "Koshi, Gandaki, Karnali and Mahakali are snow-fed. The Bagmati originates in the Mahabharat range and is rain-fed.", "odd"),
("Demography", "According to the National Population and Housing Census 2078, the population of Nepal is about:", "2.92 crore (29.16 million)", "2.65 crore (26.5 million)", "3.20 crore (32.0 million)", "2.80 crore (28.0 million)", "Census 2078: 29,164,578 with an annual growth rate of 0.92%."),
("Demography", "According to Census 2078, the annual population growth rate of Nepal is:", "0.92%", "1.35%", "2.25%", "0.52%", "The growth rate fell from 1.35% (2068) to 0.92% (2078)."),
("Demography", "According to Census 2078, the district with the smallest population is:", "Manang", "Mustang", "Dolpa", "Humla", "Manang has the smallest population; Kathmandu has the largest."),
("Modern history", "The Rana regime in Nepal began with the:", "Kot Massacre of 1903 BS", "Sugauli Treaty of 1872 BS", "Treaty of Betrawati of 1849 BS", "the Delhi Accord of 2007 BS", "Jung Bahadur Rana rose to power after the Kot Massacre (1903 BS / 1846 AD); Rana rule lasted until 2007 BS."),
("Modern history", "Nepal was declared a federal democratic republic by the first meeting of the Constituent Assembly on:", "15 Jestha 2065 BS", "3 Asoj 2072 BS", "7 Falgun 2007 BS", "11 Baisakh 2063 BS", "The first CA meeting on 15 Jestha 2065 (28 May 2008) abolished the monarchy."),
("Modern history", "Arrange the following events of Nepal in chronological order: 1. First general election 2. End of Rana rule (democracy) 3. Start of the Panchayat system 4. People's Movement of 2046", "2 → 1 → 3 → 4", "1 → 2 → 3 → 4", "2 → 3 → 1 → 4", "3 → 2 → 1 → 4", "Democracy 2007 BS → first general election 2015 BS → royal takeover 2017 BS and Panchayat → People's Movement 2046 BS.", "order"),
]


def main():
    rng = random.Random(20802)
    qs = []
    for i, row in enumerate(ROWS, 1):
        topic, q, c, w1, w2, w3, expl = row[:7]
        fmt = row[7] if len(row) > 7 else "mcq"
        qs.append(make_q(f"A1-CIV-{i:03d}", "A1", q, c, [w1, w2, w3], expl, rng=rng, topic=topic,
                         level=1 if fmt == "mcq" else 2, fmt=fmt, difficulty="medium" if fmt == "mcq" else "hard",
                         source="Authored from the Constitution of Nepal 2072, Civil Service Act 2049/Regulation 2050, Good Governance Act 2064, RTI Act 2064, FPFRA 2076, NPC plan documents, Census 2078",
                         status="generated"))
    dump_json(CONTENT / "authored" / "A1-civil-batch-001.json", {"source": "authoring/parta_civil_batch1.py", "questions": qs})
    print(f"{len(qs)} civil-syllabus Part A questions written")


if __name__ == "__main__":
    main()
