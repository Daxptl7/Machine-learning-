
# Fix the JSON escaping issue
import random

teamstats_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 5: TEAM STATISTICS & SPONSORSHIP
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- TEAM STATISTICS DATA (60 records - 12 teams × 5 seasons)
-- =============================================

INSERT INTO TeamStats (StatID, SeasonID, TeamID, MatchesPlayed, MatchesWon, MatchesLost, MatchesTied, Points, Ranks, TotalRaidPoints, TotalTacklePoints, AllOutsInflicted, AllOutsConceded, AverageMargin, WinPercentage) VALUES\n"""

stat_id = 1
for season_id in range(1, 6):
    # Generate team stats for all 12 teams
    team_data = []
    for team_id in range(1, 13):
        matches_played = random.randint(18, 24)
        matches_won = random.randint(5, 18)
        matches_lost = matches_played - matches_won - random.randint(0, 2)
        matches_tied = matches_played - matches_won - matches_lost
        points = (matches_won * 5) + (matches_tied * 3)
        
        raid_points = random.randint(300, 550)
        tackle_points = random.randint(200, 400)
        allouts_inflicted = random.randint(5, 20)
        allouts_conceded = random.randint(5, 20)
        avg_margin = round(random.uniform(-5, 8), 2)
        win_pct = round((matches_won / matches_played) * 100, 2)
        
        team_data.append((team_id, points, matches_played, matches_won, matches_lost, matches_tied, 
                         raid_points, tackle_points, allouts_inflicted, allouts_conceded, avg_margin, win_pct))
    
    # Sort by points to assign ranks
    team_data.sort(key=lambda x: x[1], reverse=True)
    
    for rank, data in enumerate(team_data, 1):
        team_id, points, mp, mw, ml, mt, rp, tp, ai, ac, am, wp = data
        teamstats_sql += f"({stat_id}, {season_id}, {team_id}, {mp}, {mw}, {ml}, {mt}, {points}, {rank}, {rp}, {tp}, {ai}, {ac}, {am}, {wp})"
        
        if stat_id < 60:
            teamstats_sql += ",\n"
        else:
            teamstats_sql += ";\n"
        
        stat_id += 1

# Add Sponsorship data
teamstats_sql += """
-- =============================================
-- SPONSORSHIP DATA (100 records)
-- =============================================

INSERT INTO Sponsorship (SponsorID, SponsorName, Industry, TeamID, SeasonID, Amount, SponsorshipType, StartDate, EndDate, DeliverablesMet, ROIMetrics) VALUES\n"""

sponsors = [
    ('Vivo', 'Electronics'), ('Dream11', 'Gaming'), ('BYJU\\'s', 'Education'),
    ('Tata Motors', 'Automobile'), ('PayTM', 'Fintech'), ('PhonePe', 'Fintech'),
    ('Mahindra', 'Automobile'), ('Asian Paints', 'Paint'), ('ITC', 'FMCG'),
    ('Adidas', 'Sports Apparel'), ('Nike', 'Sports Apparel'), ('Puma', 'Sports Apparel'),
    ('Coca-Cola', 'Beverage'), ('PepsiCo', 'Beverage'), ('Gatorade', 'Sports Drink'),
    ('Airtel', 'Telecom'), ('Jio', 'Telecom'), ('Vodafone', 'Telecom'),
    ('HDFC Bank', 'Banking'), ('ICICI Bank', 'Banking'), ('SBI', 'Banking')
]

sponsor_types = ['Title', 'Official', 'Associate', 'Kit']

sponsor_id = 1
for season_id in range(1, 6):
    for team_id in range(1, 13):
        # 1-2 sponsors per team per season
        num_sponsors = random.randint(1, 2)
        for _ in range(num_sponsors):
            sponsor_name, industry = random.choice(sponsors)
            amount = random.randint(5000000, 50000000)
            sponsor_type = random.choice(sponsor_types)
            
            # Date ranges based on season
            season_dates = {
                1: ('2020-07-01', '2020-10-31'),
                2: ('2021-12-01', '2022-03-31'),
                3: ('2022-10-01', '2023-02-28'),
                4: ('2023-12-01', '2024-03-31'),
                5: ('2024-10-01', '2025-03-31')
            }
            start_date, end_date = season_dates[season_id]
            
            deliverables = 1 if random.random() > 0.2 else 0
            roi = round(random.uniform(1.2, 3.5), 2)
            engagement = random.randint(50000, 500000)
            
            json_data = '{"roi": ' + str(roi) + ', "engagement": ' + str(engagement) + '}'
            
            teamstats_sql += f"({sponsor_id}, '{sponsor_name}', '{industry}', {team_id}, {season_id}, {amount}, '{sponsor_type}', '{start_date}', '{end_date}', {deliverables}, '{json_data}')"
            
            if sponsor_id < 100:
                teamstats_sql += ",\n"
            else:
                teamstats_sql += ";\n"
            
            sponsor_id += 1
            
            if sponsor_id > 100:
                break
        if sponsor_id > 100:
            break
    if sponsor_id > 100:
        break

teamstats_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'TeamStats' AS TableName, COUNT(*) AS RecordCount FROM TeamStats;
SELECT 'Sponsorship' AS TableName, COUNT(*) AS RecordCount FROM Sponsorship;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part5_TeamStats_Sponsorship.sql', 'w', encoding='utf-8') as f:
    f.write(teamstats_sql)

print("✅ Part 5: TeamStats & Sponsorship Data Generated")
print("Records: 60 TeamStats + 100 Sponsorships = 160 records")
print("File: PKL_Data_Insert_Part5_TeamStats_Sponsorship.sql\n")
