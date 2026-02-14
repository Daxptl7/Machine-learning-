
# Generate Player data - 300 realistic players across 12 teams
import random

player_first_names = [
    'Pardeep', 'Pawan', 'Rahul', 'Ajay', 'Deepak', 'Sandeep', 'Naveen', 'Rohit', 'Sunil', 'Vishal',
    'Mohit', 'Nitin', 'Manjeet', 'Sachin', 'Vikash', 'Ran Singh', 'Surjeet', 'Jaideep', 'Ravinder',
    'Abozar', 'Fazel', 'Mohammad', 'Dong Gyu', 'Jang Kun', 'Kim', 'Meraj', 'Aslam', 'Rishank',
    'Siddharth', 'Amit', 'Surender', 'Rajesh', 'Vinay', 'Ashish', 'Gaurav', 'Anup', 'Girish',
    'Maninder', 'Shabeer', 'Nilesh', 'Rajneesh', 'Vikas', 'Sagar', 'Sumit', 'Joginder', 'Hadi',
    'Shrikant', 'Parvesh', 'Jasvir', 'Kuldeep', 'Arjun', 'Monu', 'Jeeva', 'Selvamani', 'Anil'
]

player_last_names = [
    'Narwal', 'Kumar', 'Chaudhari', 'Thakur', 'Singh', 'Nada', 'Goyat', 'Hooda', 'Desai', 'Pahal',
    'Yadav', 'Gulia', 'Chillar', 'Tanwar', 'Kandola', 'Patil', 'Sharma', 'Patel', 'Mehra', 'Reddy',
    'Irani', 'Maghsoudlou', 'Atrachali', 'Lee', 'Park', 'Shekhawat', 'Inamdar', 'Devadiga', 'Deshwal',
    'Malik', 'Verma', 'Bhainswal', 'More', 'Jadhav', 'Kadian', 'Tomar', 'Rao', 'Chahal', 'Bapu'
]

positions = ['Left Raider', 'Right Raider', 'Left Corner', 'Right Corner', 'Left Cover', 'Right Cover', 'All-Rounder']
roles = ['Raider', 'Defender', 'All-Rounder']

players_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 2: PLAYER DATA (300 Players)
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- PLAYER DATA (300 Players - 25 per team)
-- =============================================

INSERT INTO Player (PlayerID, Name, DOB, Nationality, ROLE, TeamID, Height, Weight, PlayingPosition, JerseyNumber, Experience, Salary, MarketValue, SocialMediaFollowers) VALUES\n"""

player_id = 1
for team_id in range(1, 13):  # 12 teams
    for i in range(25):  # 25 players per team
        name = f"{random.choice(player_first_names)} {random.choice(player_last_names)}"
        # Generate DOB between 1990-2005
        year = random.randint(1990, 2005)
        month = random.randint(1, 12)
        day = random.randint(1, 28)
        dob = f"{year}-{month:02d}-{day:02d}"
        
        nationality = 'Indian' if random.random() > 0.1 else random.choice(['Iranian', 'Korean', 'Bangladeshi'])
        role = random.choice(roles)
        height = round(random.uniform(1.65, 1.90), 2)
        weight = round(random.uniform(65, 95), 2)
        position = random.choice(positions)
        jersey = i + 1
        experience = random.randint(0, 12)
        salary = random.randint(500000, 15000000)
        market_value = salary * random.uniform(1.2, 2.5)
        followers = random.randint(5000, 500000)
        
        players_sql += f"({player_id}, '{name}', '{dob}', '{nationality}', '{role}', {team_id}, {height}, {weight}, '{position}', {jersey}, {experience}, {salary}, {market_value:.2f}, {followers})"
        
        if player_id < 300:
            players_sql += ",\n"
        else:
            players_sql += ";\n"
        
        player_id += 1

players_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'Player' AS TableName, COUNT(*) AS RecordCount FROM Player;
SELECT TeamID, COUNT(*) AS PlayerCount FROM Player GROUP BY TeamID;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part2_Players.sql', 'w', encoding='utf-8') as f:
    f.write(players_sql)

print("✅ Part 2: Player Data Generated")
print("Records: 300 players (25 per team)")
print("File: PKL_Data_Insert_Part2_Players.sql\n")
