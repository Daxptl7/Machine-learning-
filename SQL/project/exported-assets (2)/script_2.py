
# Generate Match data - 500 matches across seasons
import random
from datetime import datetime, timedelta

matches_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 3: MATCH DATA (500 Matches)
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- MATCH DATA (500 Matches across 5 seasons)
-- =============================================

INSERT INTO MatchData (MatchID, SeasonID, StadiumID, MatchDate, Team1ID, Team2ID, WinnerTeamID, ScoreTeam1, ScoreTeam2, RefereeID, MatchType, Temperature, Humidity, Attendance, MatchDuration) VALUES\n"""

match_id = 1
season_dates = {
    1: (datetime(2020, 7, 28), datetime(2020, 10, 15)),
    2: (datetime(2021, 12, 22), datetime(2022, 3, 5)),
    3: (datetime(2022, 10, 7), datetime(2023, 2, 19)),
    4: (datetime(2023, 12, 2), datetime(2024, 3, 1)),
    5: (datetime(2024, 10, 18), datetime(2025, 2, 28))
}

matches_per_season = [120, 110, 115, 118, 37]  # Total = 500

for season_id in range(1, 6):
    start_date, end_date = season_dates[season_id]
    num_matches = matches_per_season[season_id - 1]
    
    for i in range(num_matches):
        # Generate match date
        days_diff = (end_date - start_date).days
        random_days = random.randint(0, days_diff)
        match_date = start_date + timedelta(days=random_days)
        match_datetime = match_date + timedelta(hours=random.randint(18, 21), minutes=random.choice([0, 30]))
        
        # Select teams (ensure different teams)
        team1 = random.randint(1, 12)
        team2 = random.randint(1, 12)
        while team2 == team1:
            team2 = random.randint(1, 12)
        
        # Generate scores
        score1 = random.randint(20, 55)
        score2 = random.randint(20, 55)
        winner = team1 if score1 > score2 else (team2 if score2 > score1 else random.choice([team1, team2]))
        
        stadium = random.randint(1, 10)
        referee = random.randint(1, 25)
        match_type = random.choice(['League', 'League', 'League', 'League', 'Qualifier', 'Eliminator', 'Final'])
        temp = round(random.uniform(18, 35), 1)
        humidity = round(random.uniform(40, 80), 2)
        attendance = random.randint(2000, 12000)
        duration = random.randint(35, 50)
        
        matches_sql += f"({match_id}, {season_id}, {stadium}, '{match_datetime.strftime('%Y-%m-%d %H:%M:%S')}', {team1}, {team2}, {winner}, {score1}, {score2}, {referee}, '{match_type}', {temp}, {humidity}, {attendance}, {duration})"
        
        if match_id < 500:
            matches_sql += ",\n"
        else:
            matches_sql += ";\n"
        
        match_id += 1

matches_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'Match' AS TableName, COUNT(*) AS RecordCount FROM MatchData;
SELECT SeasonID, COUNT(*) AS MatchCount FROM MatchData GROUP BY SeasonID;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part3_Matches.sql', 'w', encoding='utf-8') as f:
    f.write(matches_sql)

print("✅ Part 3: Match Data Generated")
print("Records: 500 matches across 5 seasons")
print("File: PKL_Data_Insert_Part3_Matches.sql\n")
