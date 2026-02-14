
# Generate PlayerStats data - 6000+ records (12-15 players per match × 500 matches)
import random

playerstats_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 4: PLAYER STATISTICS (6000 Records)
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- PLAYER STATISTICS DATA
-- =============================================

INSERT INTO PlayerStats (StatID, MatchID, PlayerID, RaidPoints, TacklePoints, TotalPoints, SuccessfulRaids, UnsuccessfulRaids, SuccessfulTackles, UnsuccessfulTackles, PlayingMinutes, SuperRaids, SuperTackles, DoOrDieRaids, BonusPoints) VALUES\n"""

stat_id = 1

# For each match, select 12-15 random players
for match_id in range(1, 501):  # 500 matches
    num_players = random.randint(12, 15)
    selected_players = random.sample(range(1, 301), num_players)
    
    for player_id in selected_players:
        # Generate realistic stats based on player role
        raid_points = random.randint(0, 18)
        tackle_points = random.randint(0, 10)
        total_points = raid_points + tackle_points
        
        successful_raids = random.randint(0, 12)
        unsuccessful_raids = random.randint(0, 8)
        successful_tackles = random.randint(0, 7)
        unsuccessful_tackles = random.randint(0, 5)
        playing_minutes = random.randint(10, 40)
        super_raids = random.randint(0, 2)
        super_tackles = random.randint(0, 2)
        do_or_die = random.randint(0, 3)
        bonus_points = random.randint(0, 5)
        
        playerstats_sql += f"({stat_id}, {match_id}, {player_id}, {raid_points}, {tackle_points}, {total_points}, {successful_raids}, {unsuccessful_raids}, {successful_tackles}, {unsuccessful_tackles}, {playing_minutes}, {super_raids}, {super_tackles}, {do_or_die}, {bonus_points})"
        
        if stat_id < 6500:  # approximate total
            playerstats_sql += ",\n"
        
        stat_id += 1
        
        # Break to write file in chunks
        if stat_id > 6500:
            break
    
    if stat_id > 6500:
        break

playerstats_sql = playerstats_sql.rstrip(",\n") + ";\n"

playerstats_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'PlayerStats' AS TableName, COUNT(*) AS RecordCount FROM PlayerStats;
SELECT MatchID, COUNT(*) AS PlayerCount FROM PlayerStats WHERE MatchID <= 10 GROUP BY MatchID;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part4_PlayerStats.sql', 'w', encoding='utf-8') as f:
    f.write(playerstats_sql)

print("✅ Part 4: PlayerStats Data Generated")
print("Records: ~6,500 player statistics records")
print("File: PKL_Data_Insert_Part4_PlayerStats.sql\n")
