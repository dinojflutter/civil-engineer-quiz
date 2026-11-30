"""Part A (A1) civil-syllabus questions, batch 2. Compile: python authoring/parta_civil_batch2.py"""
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
# Constitution Parts 1-5
("Constitution (Parts 1–5)", "According to Article 2 of the Constitution of Nepal, sovereignty and state authority of Nepal are vested in:", "the Nepali people", "the Federal Parliament", "the President", "the Constitution itself", "Art. 2: sovereignty and state authority are vested in the Nepali people, exercised as provided in the Constitution."),
("Constitution (Parts 1–5)", "Residuary powers (matters not listed in any Schedule) under the Constitution of Nepal lie with the:", "Federation", "Provinces", "Local levels", "District Coordination Committees", "Art. 58: powers not mentioned in any list belong to the Federation."),
("Constitution (Parts 1–5)", "Under Article 16 of the Constitution of Nepal:", "no law can provide for the death penalty", "the death penalty is allowed for treason", "the death penalty is allowed for murder", "the death penalty is decided by provinces", "Art. 16(2): no law shall be made providing for the death penalty."),
("Constitution (Parts 1–5)", "Article 31 of the Constitution guarantees every citizen the right to:", "compulsory and free education up to the basic level and free education up to the secondary level", "free university education", "free education only up to grade 5", "free technical education only", "Art. 31 (right to education)."),
("Constitution (Parts 1–5)", "Which Article of the Constitution of Nepal provides the right to constitutional remedies?", "Article 46", "Article 48", "Article 30", "Article 133", "Art. 46: the right to constitutional remedy (through Art. 133 and 144 courts). Art. 48 lists duties."),
("Constitution (Parts 1–5)", "The right against untouchability and discrimination is provided in:", "Article 24", "Article 18", "Article 40", "Article 29", "Art. 24. Art. 18 is the right to equality; Art. 40 rights of Dalits; Art. 29 right against exploitation."),
("Constitution (Parts 1–5)", "Non-resident Nepali (NRN) citizenship is provided under:", "Article 14", "Article 11", "Article 10", "Article 12", "Art. 14 allows NRN citizenship with economic, social and cultural rights."),
("Constitution (Parts 1–5)", "Match the Articles with the rights: (P) Article 35 (Q) Article 36 (R) Article 37. 1. Right to housing 2. Right to health 3. Right to food", "P-2, Q-3, R-1", "P-1, Q-2, R-3", "P-3, Q-1, R-2", "P-2, Q-1, R-3", "Art. 35 health, Art. 36 food, Art. 37 housing.", "match"),
("Constitution (Parts 1–5)", "The national colour of Nepal as per Article 9 is:", "crimson", "blue", "white", "green", "National symbols: crimson colour, rhododendron flower, Danfe bird, cow animal."),
st("Constitution (Parts 1–5)", "Part 4 of the Constitution deals with Directive Principles, Policies and Obligations of the State.", "Matters in Part 4 can be enforced through the courts.", "I only", "Art. 55: Part 4 matters are not justiciable in any court."),
# Federal governance
("Federal governance", "The provincial capital of Lumbini Province is:", "Deukhuri (Dang)", "Butwal", "Bhairahawa", "Nepalgunj", "Capitals: Koshi—Biratnagar, Madhesh—Janakpur, Bagmati—Hetauda, Gandaki—Pokhara, Lumbini—Deukhuri, Karnali—Birendranagar, Sudurpashchim—Godawari (Kailali)."),
("Federal governance", "The capital of Sudurpashchim Province is:", "Godawari, Kailali", "Dhangadhi", "Dipayal", "Mahendranagar", "The provincial assembly chose Godawari Municipality in Kailali."),
("Federal governance", "The province with the largest number of districts is:", "Koshi Province (14)", "Bagmati Province (13)", "Lumbini Province (12)", "Gandaki Province (11)", "Koshi 14, Bagmati 13, Lumbini 12, Gandaki 11, Karnali 10, Sudurpashchim 9, Madhesh 8 = 77."),
("Federal governance", "The province with the fewest districts is:", "Madhesh Province", "Karnali Province", "Sudurpashchim Province", "Gandaki Province", "Madhesh Province has 8 districts."),
("Federal governance", "The total number of wards in the local levels of Nepal is:", "6,743", "7,753", "3,915", "6,553", "The 753 local levels are divided into 6,743 wards."),
("Federal governance", "The powers and functions of local levels are detailed mainly in the:", "Local Government Operation Act, 2074", "Civil Service Act, 2049", "Good Governance Act, 2064", "Public Procurement Act, 2063", "LGOA 2074 elaborates Schedule 8 powers and local government procedures."),
("Fiscal federalism", "Which of the following is NOT a type of fiscal transfer from the Federation to Provinces and Local levels?", "Revenue surplus grant", "Fiscal equalisation grant", "Conditional grant", "Special grant", "Transfers are equalisation, conditional, complementary (matching) and special grants.", "odd"),
("Fiscal federalism", "Fiscal transfers between the three levels of government are regulated by the:", "Intergovernmental Fiscal Arrangement Act, 2074", "Financial Procedures Act, 2055", "Local Government Operation Act only", "Income Tax Act, 2058", "The IGFA Act 2074 covers revenue sharing, grants and borrowing."),
# Civil service & public administration
("Civil service", "Civil Service Day (Nijamati Sewa Diwas) in Nepal is observed on:", "22 Bhadra", "1 Shrawan", "15 Jestha", "1 Asar", "Civil Service Day is marked every year on 22 Bhadra, commemorating the start of the civil service law of 2013 BS."),
("Civil service", "The Public Service Commission of Nepal was established in:", "2008 BS", "2015 BS", "2047 BS", "2072 BS", "PSC was established on 1 Asar 2008 BS (1951)."),
("Civil service", "An Engineer in the Nepal Engineering Service at officer (7th) level is a:", "gazetted third class officer", "non-gazetted first class employee", "gazetted second class officer", "classless employee", "Officer level (7th) corresponds to gazetted third class."),
("Public administration", "Transfer of authority and resources from the central government to elected local governments is called:", "devolution", "deconcentration", "delegation", "privatisation", "Deconcentration moves work to field offices of the same government; delegation transfers authority to semi-autonomous bodies."),
("Public administration", "Shifting work from a ministry to its own district-level field offices, without transferring decision powers to elected bodies, is:", "deconcentration", "devolution", "privatisation", "deregulation", "Deconcentration is administrative decentralisation within the same government."),
("Good governance", "A public hearing (sarbajanik sunuwai) organised by a government office is mainly a tool for:", "social accountability and transparency", "revenue collection", "staff promotion", "budget approval by parliament", "Citizens can question officials about services and project spending."),
("Good governance", "The national e-governance and ICT roadmap launched by the Government of Nepal in 2019 is called:", "Digital Nepal Framework", "Smart Nepal 2030", "e-Nepal Vision 2015", "Nepal IT Policy 2057", "The Digital Nepal Framework identifies sectors and initiatives for digital transformation."),
("Good governance", "Citizens can register complaints against government services through the online/central grievance system known as:", "Hello Sarkar", "Nagarik App only", "e-Bidding", "Lok Sewa Portal", "Hello Sarkar, under the Office of the Prime Minister and Council of Ministers, receives and forwards public grievances."),
# Management
("Management", "Delegation of authority in management means:", "authority can be delegated, but ultimate responsibility cannot", "both authority and responsibility are completely transferred", "neither authority nor responsibility can be transferred", "responsibility can be delegated, but authority cannot", "The superior remains accountable even after delegating authority."),
("Management", "SWOT analysis examines an organisation's:", "Strengths, Weaknesses, Opportunities and Threats", "Systems, Workforce, Objectives and Targets", "Strategy, Work, Output and Time", "Staff, Wages, Overheads and Taxes", "Strengths and weaknesses are internal; opportunities and threats are external."),
("Management", "A leadership style in which the leader takes decisions alone and expects obedience is:", "autocratic", "democratic", "laissez-faire", "participative", "Democratic leaders consult; laissez-faire leaders leave decisions to the group."),
("Management", "Kurt Lewin's three-step model of organisational change is:", "unfreeze → change → refreeze", "plan → do → check → act", "forming → storming → norming → performing", "input → process → output", "PDCA is Deming's cycle; forming–storming–norming–performing is Tuckman's model of team development.", "order"),
("Management", "Vroom's theory of motivation is known as:", "expectancy theory", "two-factor theory", "need hierarchy theory", "Theory X and Theory Y", "Motivation = expectancy × instrumentality × valence."),
("Management", "Informal communication that spreads through personal relationships in an organisation is called:", "grapevine", "chain of command", "scalar chain", "formal reporting", "The grapevine is fast but can spread rumours."),
("Management", "Kaizen, a Japanese management concept, refers to:", "continuous small improvements", "just-in-time inventory", "lifetime employment", "quality circles only", "Kaizen involves everyone in steady incremental improvement."),
("Management", "Routine, repetitive decisions handled by established rules and procedures are called:", "programmed decisions", "non-programmed decisions", "strategic decisions", "crisis decisions", "Non-programmed decisions deal with new, unstructured problems."),
# Budgeting & accounting
("Budgeting", "The document published with the federal budget that details allocations by ministry and programme is popularly called the:", "Red Book", "White Paper", "Blue Book", "Economic Survey", "The Red Book (Rato Kitab) contains budget allocations. The Economic Survey reviews the economy before the budget."),
("Budgeting", "Government expenditure in Nepal's budget is classified mainly into:", "recurrent, capital and financing expenditure", "fixed and variable expenditure", "direct and indirect expenditure", "operating and sinking fund expenditure", "Financing covers loan repayment and investments."),
("Accounting and audit", "In Nepali government accounting, 'beruju' refers to:", "audit irregularities or objections that remain to be settled", "unspent budget returned to treasury", "advance payment to contractors", "salary arrears", "Beruju is the amount or irregularity flagged by audit, to be regularised, recovered or settled."),
("Accounting and audit", "Internal audit of government offices in Nepal is conducted by offices under the:", "Financial Comptroller General Office", "Office of the Auditor General", "Commission for the Investigation of Abuse of Authority", "National Vigilance Centre", "Internal audit is a treasury function under FCGO; final audit is by the Auditor General."),
("Economy", "The central bank of Nepal, responsible for monetary policy, was established in:", "2013 BS", "2007 BS", "2022 BS", "2046 BS", "Nepal Rastra Bank was established on 14 Baisakh 2013 BS (1956)."),
("Economy", "Value Added Tax (VAT) is an example of:", "an indirect tax", "a direct tax", "a non-tax revenue", "a foreign grant", "Income tax is direct; VAT, customs and excise are indirect taxes."),
# Periodic plan & SDGs
("Development", "The Sustainable Development Goals (SDGs) consist of:", "17 goals and 169 targets to be achieved by 2030", "8 goals to be achieved by 2015", "17 goals to be achieved by 2045", "10 goals and 100 targets", "The 2030 Agenda adopted in 2015 has 17 goals and 169 targets. The 8 MDGs ended in 2015."),
("Development", "Nepal's graduation from the Least Developed Country (LDC) category was scheduled by the UN for:", "2026", "2022", "2030", "2035", "The UN General Assembly approved Nepal's graduation with a five-year preparatory period ending in 2026."),
("Environment", "Under its long-term strategy, Nepal has committed to achieving net-zero carbon emissions by:", "2045", "2030", "2050", "2070", "Nepal's Long-Term Strategy for Net-Zero Emissions (2021) targets 2045."),
("Environment", "The Paris Agreement (2015) aims to limit global temperature rise to:", "well below 2 °C above pre-industrial levels, pursuing 1.5 °C", "below 3 °C", "below 0.5 °C", "below 4 °C", "Parties submit Nationally Determined Contributions (NDCs) to meet this goal."),
("Environment", "The first national park of Nepal is:", "Chitwan National Park", "Sagarmatha National Park", "Langtang National Park", "Rara National Park", "Chitwan National Park was established in 2030 BS (1973)."),
("Environment", "The first Ramsar (wetland) site of Nepal is:", "Koshi Tappu", "Rara Lake", "Phewa Lake", "Ghodaghodi Lake", "Koshi Tappu was listed in 1987; Nepal now has 10 Ramsar sites."),
# International affairs
("International affairs", "The SAARC Secretariat is located in:", "Kathmandu", "New Delhi", "Dhaka", "Colombo", "SAARC was founded in Dhaka in 1985; its Secretariat was set up in Kathmandu in 1987."),
("International affairs", "The BIMSTEC Secretariat is located in:", "Dhaka", "Kathmandu", "Bangkok", "Colombo", "BIMSTEC (1997, Bangkok Declaration) has 7 members; Nepal joined in 2004; its Secretariat is in Dhaka."),
("International affairs", "The number of member states of SAARC is:", "8", "7", "9", "6", "Afghanistan joined in 2007 as the eighth member."),
("International affairs", "Nepal became a member of the United Nations in:", "1955", "1945", "1961", "1971", "Nepal joined the UN on 14 December 1955."),
("International affairs", "Nepal has served as a non-permanent member of the UN Security Council in:", "1969–70 and 1988–89", "1955–56 only", "2005–06", "1975–76 and 2015–16", "Nepal was elected twice to the Security Council."),
("International affairs", "Nepal's participation in UN peacekeeping missions began in:", "1958", "1974", "1990", "2005", "Nepal first contributed to the UN Observation Group in Lebanon (UNOGIL) in 1958."),
# History, personalities, infrastructure
("Modern history", "The first hydropower plant of Nepal, Pharping, was commissioned in:", "1968 BS (1911 AD)", "2013 BS", "1990 BS", "2023 BS", "Pharping Hydropower Station (500 kW) was among the first in South Asia."),
("Modern history", "Nepal's first elected Prime Minister after the general election of 2015 BS was:", "B. P. Koirala", "Matrika Prasad Koirala", "Tanka Prasad Acharya", "Mohan Shumsher", "B. P. Koirala's Nepali Congress won the 2015 BS election; he became PM in 2016 BS."),
("Modern history", "The Institute of Engineering under Tribhuvan University was established in:", "2029 BS", "2016 BS", "2045 BS", "2055 BS", "IOE was established in 2029 BS (1972); TU itself in 2016 BS (1959)."),
("Infrastructure", "The largest hydropower project of Nepal in operation, with an installed capacity of 456 MW, is:", "Upper Tamakoshi", "Kaligandaki A", "Middle Marsyangdi", "Kulekhani I", "Upper Tamakoshi (Dolakha) was commissioned in 2021. Kaligandaki A is 144 MW."),
("Infrastructure", "The first storage (reservoir)-type hydropower project of Nepal is:", "Kulekhani I", "Kaligandaki A", "Upper Tamakoshi", "Marsyangdi", "Kulekhani I (60 MW, Makwanpur) uses the Indra Sarobar reservoir."),
("Infrastructure", "The first highway linking Kathmandu with the Terai, built in the 1950s, is the:", "Tribhuvan Rajpath", "Prithvi Highway", "Araniko Highway", "Mahendra Highway", "Tribhuvan Rajpath (Kathmandu–Hetauda–Birgunj route) opened in 2013 BS."),
# Geography & resources
("Geography of Nepal", "The total area of Nepal according to the revised official map of 2077 BS is:", "147,516 sq km", "147,181 sq km", "140,800 sq km", "154,000 sq km", "The 2020 map including Limpiyadhura, Lipulekh and Kalapani added 335 sq km to the earlier 147,181 sq km."),
("Geography of Nepal", "Arrange the physiographic regions of Nepal from south to north: 1. Siwalik (Churia) 2. Terai 3. High Himal 4. Middle Mountains (Mahabharat and midlands)", "2 → 1 → 4 → 3", "1 → 2 → 4 → 3", "2 → 4 → 1 → 3", "4 → 1 → 2 → 3", "Terai → Siwalik → Middle Mountains → High Mountains → High Himal.", "order"),
("Geography of Nepal", "The longest river of Nepal is the:", "Karnali", "Koshi", "Gandaki", "Bagmati", "The Karnali flows about 507 km within Nepal."),
("Geography of Nepal", "The deepest lake of Nepal is:", "Shey Phoksundo", "Rara", "Tilicho", "Phewa", "Phoksundo (Dolpa) is the deepest; Rara (Mugu) is the largest."),
("Demography", "According to Census 2078, the share of Nepal's population living in the Terai is about:", "53.6%", "40.3%", "6.1%", "70%", "Terai ≈ 53.6%, Hill ≈ 40.3%, Mountain ≈ 6.1%."),
("Demography", "According to Census 2078, the literacy rate (5 years and above) of Nepal is about:", "76.2%", "65.9%", "85.5%", "54.1%", "Census 2068: 65.9%; Census 2078: 76.2%."),
("Natural resources", "Which mineral is the main raw material for the cement industry, found in many districts of Nepal?", "Limestone", "Mica", "Copper ore", "Magnesite only", "Limestone is quarried for cement in Udayapur, Makwanpur, Dang, Palpa and other districts."),
st("Geography of Nepal", "The Hill (mid-mountain) belt covers the largest share of Nepal's area.", "The Terai belt has the largest share of Nepal's population.", "Both I and II", "By area: Mountain about 35%, Hill about 42%, Terai about 23%. By population, the Terai is the largest (about 53.6%)."),
]


def main():
    rng = random.Random(20804)
    qs = []
    for i, row in enumerate(ROWS, 1):
        topic, q, c, w1, w2, w3, expl = row[:7]
        fmt = row[7] if len(row) > 7 else "mcq"
        qs.append(make_q(f"A1-CIV2-{i:03d}", "A1", q, c, [w1, w2, w3], expl, rng=rng, topic=topic,
                         level=1 if fmt == "mcq" else 2, fmt=fmt, difficulty="medium" if fmt == "mcq" else "hard",
                         source="Authored from the Constitution of Nepal 2072, LGOA 2074, IGFA Act 2074, Census 2078, NPC/MoF documents, Survey Department",
                         status="generated"))
    dump_json(CONTENT / "authored" / "A1-civil-batch-002.json", {"source": "authoring/parta_civil_batch2.py", "questions": qs})
    print(f"{len(qs)} civil-syllabus Part A questions written")


if __name__ == "__main__":
    main()
