"""
Retained Players Data for IPL 2027 (Updated from Official Retained Player List)
"""

# Retained players/Playing Squad with their salaries (in rupees)
# Source: Official TATA IPL 2027 - Retained Player List
# Deduction values are in Lakhs (e.g., 340 = 3.4 Cr)
# 1 Lakh = 100,000 Rupees, 1 Cr = 100 Lakhs = 10,000,000 Rupees
RETAINED_PLAYERS = {
    # CSK: 19 players | 6 overseas | Total: 99.95 Cr | Remaining: 28.05 Cr
    "CSK": [
        ("Akeal Hosein", 20000000, True),  # 200 L *
        ("Anshul Kamboj", 34000000, False),  # 340 L
        ("Ayush Mhatre", 3000000, False),  # 30 L
        ("Dewald Brevis", 22000000, True),  # 220 L *
        ("Gurjapneet Singh", 22000000, False),  # 220 L
        ("Jack Edwards", 30000000, True),  # 300 L * (T)
        ("Jamie Overton", 15000000, True),  # 150 L *
        ("Kartik Sharma", 142000000, False),  # 1420 L
        ("Liam Livingstone", 60000000, True),  # 600 L * (T)
        ("Mukesh Choudhary", 3000000, False),  # 30 L
        ("Noor Ahmad", 100000000, True),  # 1000 L *
        ("Rahul Chahar", 52000000, False),  # 520 L
        ("Ramakrishna Ghosh", 3000000, False),  # 30 L
        ("Ruturaj Gaikwad", 180000000, False),  # 1800 L
        ("Sanju Samson", 180000000, False),  # 1800 L
        ("Sarfaraz Khan", 7500000, False),  # 75 L
        ("Shivam Dube", 120000000, False),  # 1200 L
        ("Shreyas Gopal", 3000000, False),  # 30 L
        ("Urvil Patel", 3000000, False),  # 30 L
    ],
    # DC: 16 players | 4 overseas | Total: 85.00 Cr | Remaining: 39.50 Cr
    "DC": [
        ("Ashutosh Sharma", 38000000, False),  # 380 L
        ("Auqib Dar", 84000000, False),  # 840 L
        ("Axar Patel", 165000000, False),  # 1650 L
        ("David Miller", 20000000, True),  # 200 L *
        ("KL Rahul", 140000000, False),  # 1400 L
        ("Kyle Jamieson", 20000000, True),  # 200 L *
        ("Lungisani Ngidi", 20000000, True),  # 200 L *
        ("Madhav Tiwari", 4000000, False),  # 40 L
        ("Mukesh Kumar", 80000000, False),  # 800 L
        ("Prithvi Shaw", 7500000, False),  # 75 L
        ("Rishabh Pant", 150000000, False),  # 1500 L (T)
        ("Sameer Rizvi", 9500000, False),  # 95 L
        ("Tripurana Vijay", 3000000, False),  # 30 L
        ("Tristan Stubbs", 100000000, True),  # 1000 L *
        ("Vipraj Nigam", 5000000, False),  # 50 L
        ("Zeeshan Ansari", 4000000, False),  # 40 L (T)
    ],
    # GT: 22 players | 6 overseas | Total: 121.25 Cr | Remaining: 8.75 Cr
    "GT": [
        ("Anuj Rawat", 3000000, False),  # 30 L
        ("Ashok Sharma", 9000000, False),  # 90 L
        ("Glenn Phillips", 20000000, True),  # 200 L *
        ("Gurnoor Singh Brar", 13000000, False),  # 130 L
        ("Harshal Patel", 40000000, False),  # 400 L (T)
        ("Jason Holder", 70000000, True),  # 700 L *
        ("Jayant Yadav", 7500000, False),  # 75 L
        ("Jos Buttler", 157500000, True),  # 1575 L *
        ("Kagiso Rabada", 107500000, True),  # 1075 L *
        ("Kumar Kushagra", 6500000, False),  # 65 L
        ("Manav Suthar", 3000000, False),  # 30 L
        ("Mohammad Siraj", 122500000, False),  # 1225 L
        ("Mohd. Arshad Khan", 13000000, False),  # 130 L
        ("Nishant Sindhu", 3000000, False),  # 30 L
        ("Prasidh Krishna", 95000000, False),  # 950 L
        ("R. Sai Kishore", 20000000, False),  # 200 L
        ("Rahul Tewatia", 40000000, False),  # 400 L
        ("Rashid Khan", 180000000, True),  # 1800 L *
        ("Sai Sudharsan", 85000000, False),  # 850 L
        ("Shubman Gill", 165000000, False),  # 1650 L
        ("Tom Banton", 20000000, True),  # 200 L *
        ("Washington Sundar", 32000000, False),  # 320 L
    ],
    # KKR: 17 players | 5 overseas | Total: 82.35 Cr | Remaining: 41.65 Cr
    "KKR": [
        ("Angkrish Raghuvanshi", 30000000, False),  # 300 L
        ("Anukul Roy", 4000000, False),  # 40 L
        ("Cameron Green", 252000000, True),  # 2520 L *
        ("Finn Allen", 20000000, True),  # 200 L *
        ("Harshit Rana", 40000000, False),  # 400 L
        ("Kartik Tyagi", 3000000, False),  # 30 L
        ("Manish Pandey", 7500000, False),  # 75 L
        ("Prashant Solanki", 3000000, False),  # 30 L
        ("Ramandeep Singh", 40000000, False),  # 400 L
        ("Rinku Singh", 130000000, False),  # 1300 L
        ("Rovman Powell", 15000000, True),  # 150 L *
        ("Sarthak Ranjan", 3000000, False),  # 30 L
        ("Saurabh Dubey", 3000000, False),  # 30 L
        ("Sunil Narine", 120000000, True),  # 1200 L *
        ("Tim Seifert", 15000000, True),  # 150 L *
        ("Vaibhav Arora", 18000000, False),  # 180 L
        ("Varun Chakaravarthy", 120000000, False),  # 1200 L
    ],
    # LSG: 18 players | 5 overseas | Total: 82.55 Cr | Remaining: 47.45 Cr
    "LSG": [
        ("Abdul Samad", 42000000, False),  # 420 L
        ("Aiden Markram", 20000000, True),  # 200 L *
        ("Akash Singh", 3000000, False),  # 30 L
        ("Akshat Raghuwanshi", 22000000, False),  # 220 L
        ("Arjun Tendulkar", 3000000, False),  # 30 L
        ("Arshin Kulkarni", 3000000, False),  # 30 L
        ("Ayush Badoni", 40000000, False),  # 400 L
        ("Digvesh Rathi", 3000000, False),  # 30 L
        ("Josh Inglis", 86000000, True),  # 860 L *
        ("Kuldeep Yadav", 132500000, False),  # 1325 L (T)
        ("Mayank Yadav", 110000000, False),  # 1100 L
        ("Mitchell Marsh", 34000000, True),  # 340 L *
        ("Mohsin Khan", 40000000, False),  # 400 L
        ("Mukul Choudhary", 26000000, False),  # 260 L
        ("Nicholas Pooran", 210000000, True),  # 2100 L *
        ("Prince Yadav", 3000000, False),  # 30 L
        ("Sam Curran", 24000000, True),  # 240 L * (T)
        ("Shahbaz Ahmed", 24000000, False),  # 240 L
    ],
    # MI: 16 players | 6 overseas | Total: 97.40 Cr | Remaining: 32.60 Cr
    "MI": [
        ("Arshdeep Singh", 180000000, False),  # 1800 L (T)
        ("Ashwani Kumar", 3000000, False),  # 30 L
        ("Corbin Bosch", 7500000, True),  # 75 L *
        ("Jasprit Bumrah", 180000000, False),  # 1800 L
        ("Mitchell Santner", 20000000, True),  # 200 L *
        ("Naman Dhir", 52500000, False),  # 525 L
        ("Quinton de Kock", 10000000, True),  # 100 L *
        ("Raghu Sharma", 3000000, False),  # 30 L
        ("Raj Angad Bawa", 3000000, False),  # 30 L
        ("Rohit Sharma", 163000000, False),  # 1630 L
        ("Ryan Rickelton", 10000000, True),  # 100 L *
        ("Shardul Thakur", 20000000, False),  # 200 L
        ("Sherfane Rutherford", 26000000, True),  # 260 L *
        ("Suryakumar Yadav", 163500000, False),  # 1635 L
        ("Tilak Varma", 80000000, False),  # 800 L
        ("Will Jacks", 52500000, True),  # 525 L *
    ],
    # PBKS: 19 players | 6 overseas | Total: 111.40 Cr | Remaining: 18.60 Cr
    "PBKS": [
        ("Azmatullah Omarzai", 24000000, True),  # 240 L *
        ("Ben Dwarshuis", 44000000, True),  # 440 L *
        ("Cooper Connolly", 30000000, True),  # 300 L *
        ("Hardik Pandya", 180000000, False),  # 1800 L (T)
        ("Harnoor Pannu", 3000000, False),  # 30 L
        ("Harpreet Brar", 15000000, False),  # 150 L
        ("Marco Jansen", 70000000, True),  # 700 L *
        ("Marcus Stoinis", 110000000, True),  # 1100 L *
        ("Musheer Khan", 3000000, False),  # 30 L
        ("Prabhsimran Singh", 40000000, False),  # 400 L
        ("Priyansh Arya", 38000000, False),  # 380 L
        ("Shashank Singh", 55000000, False),  # 550 L
        ("Shreyas Iyer", 267500000, False),  # 2675 L
        ("Suryansh Shedge", 3000000, False),  # 30 L
        ("Vishnu Vinod", 9500000, False),  # 95 L
        ("Vyshak Vijaykumar", 18000000, False),  # 180 L
        ("Xavier Bartlett", 8000000, True),  # 80 L *
        ("Yash Thakur", 16000000, False),  # 160 L
        ("Yuzvendra Chahal", 180000000, False),  # 1800 L
    ],
    # RR: 19 players | 5 overseas | Total: 102.95 Cr | Remaining: 27.05 Cr
    "RR": [
        ("Aman Rao Perala", 3000000, False),  # 30 L
        ("Brijesh Sharma", 3000000, False),  # 30 L
        ("Dasun Shanaka", 20000000, True),  # 200 L *
        ("Dhruv Jurel", 140000000, False),  # 1400 L
        ("Donovan Ferreira", 10000000, True),  # 100 L *
        ("Jofra Archer", 125000000, True),  # 1250 L *
        ("Lhuan-dre Pretorius", 3000000, True),  # 30 L *
        ("Manimaran Siddharth", 7500000, False),  # 75 L (T)
        ("Mohammed Shami", 80000000, False),  # 800 L (T)
        ("Nandre Burger", 35000000, True),  # 350 L *
        ("Ravi Bishnoi", 72000000, False),  # 720 L
        ("Ravindra Jadeja", 140000000, False),  # 1400 L
        ("Riyan Parag", 140000000, False),  # 1400 L
        ("Sandeep Sharma", 40000000, False),  # 400 L
        ("Shubham Dubey", 8000000, False),  # 80 L
        ("Sushant Mishra", 9000000, False),  # 90 L
        ("Vaibhav Sooryavanshi", 11000000, False),  # 110 L
        ("Yash Raj Punja", 3000000, False),  # 30 L
        ("Yashasvi Jaiswal", 180000000, False),  # 1800 L
    ],
    # RCB: 20 players | 7 overseas | Total: 115.85 Cr | Remaining: 14.15 Cr
    "RCB": [
        ("Abhinandan Singh", 3000000, False),  # 30 L
        ("Bhuvneshwar Kumar", 107500000, False),  # 1075 L
        ("Devdutt Padikkal", 20000000, False),  # 200 L
        ("Jacob Duffy", 20000000, True),  # 200 L *
        ("Jitesh Sharma", 110000000, False),  # 1100 L
        ("Jordan Cox", 7500000, True),  # 75 L *
        ("Josh Hazlewood", 125000000, True),  # 1250 L *
        ("Kanishk Chouhan", 3000000, False),  # 30 L
        ("Krunal Pandya", 57500000, False),  # 575 L
        ("Nuwan Thushara", 16000000, True),  # 160 L *
        ("Phil Salt", 115000000, True),  # 1150 L *
        ("Rajat Patidar", 110000000, False),  # 1100 L
        ("Rasikh Dar", 60000000, False),  # 600 L
        ("Romario Shepherd", 15000000, True),  # 150 L *
        ("Suyash Sharma", 26000000, False),  # 260 L
        ("Tim David", 30000000, True),  # 300 L *
        ("Venkatesh Iyer", 70000000, False),  # 700 L
        ("Vicky Ostwal", 3000000, False),  # 30 L
        ("Virat Kohli", 210000000, False),  # 2100 L
        ("Yash Dayal", 50000000, False),  # 500 L
    ],
    # SRH: 18 players | 5 overseas | Total: 89.85 Cr | Remaining: 40.15 Cr
    "SRH": [
        ("Abhishek Sharma", 140000000, False),  # 1400 L
        ("Aniket Verma", 3000000, False),  # 30 L
        ("Brydon Carse", 10000000, True),  # 100 L *
        ("Eshan Malinga", 12000000, True),  # 120 L *
        ("Harsh Dubey", 3000000, False),  # 30 L
        ("Heinrich Klaasen", 230000000, True),  # 2300 L *
        ("Ishan Kishan", 112500000, False),  # 1125 L
        ("Khaleel Ahmed", 48000000, False),  # 480 L (T)
        ("Krains Fuletra", 3000000, False),  # 30 L
        ("Nathan Ellis", 20000000, True),  # 200 L * (T)
        ("Nitish Kumar Reddy", 60000000, False),  # 600 L
        ("Pat Cummins", 180000000, True),  # 1800 L *
        ("Praful Hinge", 3000000, False),  # 30 L
        ("Sakib Hussain", 3000000, False),  # 30 L
        ("Salil Arora", 15000000, False),  # 150 L
        ("Shivang Kumar", 3000000, False),  # 30 L
        ("Smaran Ravichandran", 3000000, False),  # 30 L
        ("T. Natarajan", 50000000, False),  # 500 L (T)
    ],
}


def get_total_retained_cost(team_code: str) -> int:
    """Get total cost of retained players for a team"""
    if team_code not in RETAINED_PLAYERS:
        return 0
    # FIX: Handle 2 or 3 elements in the tuple
    total = 0
    for entry in RETAINED_PLAYERS[team_code]:
        # entry[1] is always the salary/price
        total += entry[1]
    return total


def get_remaining_purse(team_code: str, initial_purse: int) -> int:
    """Return the purse as-is since TEAMS config already has remaining purse values

    NOTE: The TEAMS config in config.py already contains the REMAINING purse
    after retained players have been deducted. We should NOT subtract again.
    This function now simply returns the initial_purse passed to it.
    """
    return initial_purse
