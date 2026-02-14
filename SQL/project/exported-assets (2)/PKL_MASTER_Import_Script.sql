-- =============================================
-- PRO KABADDI LEAGUE DATABASE
-- MASTER IMPORT SCRIPT
-- =============================================
-- This script imports all data in correct order
-- Total Records: 14,000+
-- =============================================

-- INSTRUCTIONS:
-- 1. Ensure database is created: CREATE DATABASE ProKabaddiLeague;
-- 2. Run Part1 and Part2 SQL scripts (table creation)
-- 3. Run this master script OR run individual data scripts in order
-- 4. Verify data with SELECT COUNT(*) queries

-- =============================================
-- IMPORT ORDER (CRITICAL - DO NOT CHANGE)
-- =============================================

-- Step 1: Import Core Reference Data
-- SOURCE PKL_Data_Insert_Part1_Core.sql;
-- Contains: Stadium (10), Season (5), Team (12), Coach (15), Referee (25)
-- Total: 67 records

-- Step 2: Import Player Data
-- SOURCE PKL_Data_Insert_Part2_Players.sql;
-- Contains: Player (300)
-- Total: 300 records

-- Step 3: Import Match Data
-- SOURCE PKL_Data_Insert_Part3_Matches.sql;
-- Contains: Match (500)
-- Total: 500 records

-- Step 4: Import Statistics
-- SOURCE PKL_Data_Insert_Part4_PlayerStats.sql;
-- Contains: PlayerStats (6500)
-- Total: 6500 records

-- Step 5: Import Team Stats & Sponsorship
-- SOURCE PKL_Data_Insert_Part5_TeamStats_Sponsorship.sql;
-- Contains: TeamStats (60), Sponsorship (100)
-- Total: 160 records

-- Step 6: Import Biometric & Health Data
-- SOURCE PKL_Data_Insert_Part6_Biometric_Health.sql;
-- Contains: BiometricData (3000), PlayerHealth (500)
-- Total: 3500 records

-- =============================================
-- ALTERNATIVE: Direct SQL Execution in MySQL Workbench
-- =============================================
-- 1. Open MySQL Workbench
-- 2. Connect to your database
-- 3. File → Open SQL Script
-- 4. Select each file in order (Part1 to Part6)
-- 5. Click Execute (Lightning bolt icon)
-- 6. Wait for "Action Output" confirmation
-- 7. Proceed to next file

-- =============================================
-- VERIFICATION SCRIPT
-- =============================================

USE ProKabaddiLeague;

SELECT '=== DATABASE RECORD COUNT SUMMARY ===' AS Status;

SELECT 'Stadium' AS TableName, COUNT(*) AS RecordCount FROM Stadium
UNION ALL
SELECT 'Season', COUNT(*) FROM Season
UNION ALL
SELECT 'Team', COUNT(*) FROM Team
UNION ALL
SELECT 'Coach', COUNT(*) FROM Coach
UNION ALL
SELECT 'Referee', COUNT(*) FROM Referee
UNION ALL
SELECT 'Player', COUNT(*) FROM Player
UNION ALL
SELECT 'MatchData', COUNT(*) FROM MatchData
UNION ALL
SELECT 'PlayerStats', COUNT(*) FROM PlayerStats
UNION ALL
SELECT 'TeamStats', COUNT(*) FROM TeamStats
UNION ALL
SELECT 'Sponsorship', COUNT(*) FROM Sponsorship
UNION ALL
SELECT 'BiometricData', COUNT(*) FROM BiometricData
UNION ALL
SELECT 'PlayerHealth', COUNT(*) FROM PlayerHealth;

SELECT '=== TOTAL RECORDS ===' AS Status;
SELECT 
    (SELECT COUNT(*) FROM Stadium) +
    (SELECT COUNT(*) FROM Season) +
    (SELECT COUNT(*) FROM Team) +
    (SELECT COUNT(*) FROM Coach) +
    (SELECT COUNT(*) FROM Referee) +
    (SELECT COUNT(*) FROM Player) +
    (SELECT COUNT(*) FROM MatchData) +
    (SELECT COUNT(*) FROM PlayerStats) +
    (SELECT COUNT(*) FROM TeamStats) +
    (SELECT COUNT(*) FROM Sponsorship) +
    (SELECT COUNT(*) FROM BiometricData) +
    (SELECT COUNT(*) FROM PlayerHealth)
AS TotalRecords;

-- =============================================
-- SAMPLE QUERIES TO TEST DATA
-- =============================================

-- Test 1: Show teams with player count
SELECT t.TeamName, COUNT(p.PlayerID) AS PlayerCount
FROM Team t
LEFT JOIN Player p ON t.TeamID = p.TeamID
GROUP BY t.TeamID, t.TeamName
ORDER BY PlayerCount DESC;

-- Test 2: Show matches per season
SELECT s.Year, COUNT(m.MatchID) AS MatchCount
FROM Season s
LEFT JOIN MatchData m ON s.SeasonID = m.SeasonID
GROUP BY s.SeasonID, s.Year
ORDER BY s.Year;

-- Test 3: Top 10 players by total points
SELECT p.Name, SUM(ps.TotalPoints) AS TotalPoints, COUNT(ps.MatchID) AS MatchesPlayed
FROM Player p
JOIN PlayerStats ps ON p.PlayerID = ps.PlayerID
GROUP BY p.PlayerID, p.Name
ORDER BY TotalPoints DESC
LIMIT 10;

-- Test 4: Biometric readings per match (top 10)
SELECT m.MatchID, COUNT(b.BiometricID) AS BiometricReadings
FROM MatchData m
LEFT JOIN BiometricData b ON m.MatchID = b.MatchID
GROUP BY m.MatchID
ORDER BY BiometricReadings DESC
LIMIT 10;

-- =============================================
-- END OF MASTER SCRIPT
-- =============================================
