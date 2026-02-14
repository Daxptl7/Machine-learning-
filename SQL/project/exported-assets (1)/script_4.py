# Generate sample complex SQL queries for the project
sample_queries = """
-- =============================================
-- ADVANCED SQL QUERIES FOR PRO KABADDI LEAGUE DATABASE
-- Complex queries demonstrating database functionality
-- =============================================

-- Query 1: Top performing raiders with biometric analysis
-- Find raiders who scored most points while maintaining optimal heart rate
SELECT 
    p.Name,
    p.TeamID,
    t.TeamName,
    AVG(ps.RaidPoints) AS AvgRaidPoints,
    AVG(bd.HeartRate) AS AvgHeartRate,
    AVG(bd.FatigueIndex) AS AvgFatigueIndex,
    COUNT(ps.MatchID) AS MatchesPlayed
FROM Player p
JOIN PlayerStats ps ON p.PlayerID = ps.PlayerID
JOIN BiometricData bd ON p.PlayerID = bd.PlayerID AND ps.MatchID = bd.MatchID
JOIN Team t ON p.TeamID = t.TeamID
WHERE p.ROLE = 'Raider' 
    AND bd.HeartRate BETWEEN 120 AND 180
    AND ps.RaidPoints > 5
GROUP BY p.PlayerID, p.Name, p.TeamID, t.TeamName
HAVING COUNT(ps.MatchID) >= 5
ORDER BY AvgRaidPoints DESC, AvgFatigueIndex ASC
LIMIT 10;

-- Query 2: Injury risk prediction with performance correlation
-- Analyze players with high injury risk and their performance decline
SELECT 
    p.Name,
    t.TeamName,
    ra.InjuryRiskScore,
    AVG(ps.TotalPoints) AS AvgPoints,
    COUNT(ih.InjuryID) AS PreviousInjuries,
    ih.BodyPart AS MostCommonInjury,
    AVG(bd.StressLevel) AS AvgStressLevel
FROM Player p
JOIN RiskAssessment ra ON p.PlayerID = ra.PlayerID
JOIN PlayerStats ps ON p.PlayerID = ps.PlayerID
JOIN Team t ON p.TeamID = t.TeamID
LEFT JOIN InjuryHistory ih ON p.PlayerID = ih.PlayerID
LEFT JOIN BiometricData bd ON p.PlayerID = bd.PlayerID
WHERE ra.InjuryRiskScore > 70
    AND ra.Date >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
GROUP BY p.PlayerID, p.Name, t.TeamName, ra.InjuryRiskScore, ih.BodyPart
ORDER BY ra.InjuryRiskScore DESC, AvgPoints DESC;

-- Query 3: Advanced touch detection accuracy analysis
-- Compare AI decisions vs human referee decisions
SELECT 
    dr.DecisionType,
    COUNT(*) AS TotalDecisions,
    SUM(CASE WHEN dr.AIDecision = dr.HumanRefereeDecision THEN 1 ELSE 0 END) AS MatchingDecisions,
    ROUND((SUM(CASE WHEN dr.AIDecision = dr.HumanRefereeDecision THEN 1 ELSE 0 END) * 100.0 / COUNT(*)), 2) AS AccuracyPercentage,
    AVG(dr.ConfidenceLevel) AS AvgConfidenceLevel,
    AVG(dr.ProcessingTime) AS AvgProcessingTime
FROM DigitalReferee dr
JOIN Match m ON dr.MatchID = m.MatchID
WHERE m.MatchDate >= DATE_SUB(CURDATE(), INTERVAL 60 DAY)
GROUP BY dr.DecisionType
ORDER BY AccuracyPercentage DESC;

-- Query 4: Fan engagement impact on team performance
-- Correlate fan engagement with team performance
SELECT 
    t.TeamName,
    m.MatchDate,
    CASE WHEN m.WinnerTeamID = t.TeamID THEN 'Won' ELSE 'Lost' END AS Result,
    AVG(fe.IntensityLevel) AS AvgFanIntensity,
    AVG(fe.SentimentScore) AS AvgSentiment,
    AVG(sm.TrendingScore) AS AvgTrendingScore,
    AVG(va.ViewerCount) AS AvgViewers
FROM Team t
JOIN Match m ON (t.TeamID = m.Team1ID OR t.TeamID = m.Team2ID)
JOIN FanEngagement fe ON m.MatchID = fe.MatchID AND t.TeamID = fe.TeamID
JOIN SocialMetrics sm ON m.MatchID = sm.MatchID
JOIN ViewerAnalytics va ON m.MatchID = va.MatchID
WHERE m.MatchDate >= DATE_SUB(CURDATE(), INTERVAL 90 DAY)
GROUP BY t.TeamID, t.TeamName, m.MatchID, m.MatchDate, Result
ORDER BY t.TeamName, m.MatchDate;

-- Query 5: Performance prediction accuracy evaluation
-- Compare predicted vs actual performance
SELECT 
    p.Name,
    pp.PredictionDate,
    pp.PredictedScore,
    pp.ActualScore,
    pp.PredictionError,
    ABS(pp.PredictedScore - pp.ActualScore) AS AbsoluteError,
    CASE 
        WHEN ABS(pp.PredictedScore - pp.ActualScore) <= 2 THEN 'Excellent'
        WHEN ABS(pp.PredictedScore - pp.ActualScore) <= 5 THEN 'Good'
        WHEN ABS(pp.PredictedScore - pp.ActualScore) <= 10 THEN 'Average'
        ELSE 'Poor'
    END AS PredictionQuality,
    pp.ModelAccuracy,
    ps.TotalPoints AS ActualTotalPoints
FROM PerformancePrediction pp
JOIN Player p ON pp.PlayerID = p.PlayerID
JOIN PlayerStats ps ON pp.MatchID = ps.MatchID AND pp.PlayerID = ps.PlayerID
WHERE pp.ActualScore IS NOT NULL
ORDER BY AbsoluteError ASC, pp.ModelAccuracy DESC;

-- Query 6: Wellness and nutrition impact on performance
-- Analyze correlation between wellness metrics and performance
SELECT 
    p.Name,
    t.TeamName,
    AVG(wi.OverallWellness) AS AvgWellness,
    AVG(wi.PhysicalWellness) AS AvgPhysicalWellness,
    AVG(wi.NutritionalWellness) AS AvgNutritionalWellness,
    AVG(wi.RecoveryWellness) AS AvgRecoveryWellness,
    AVG(nl.NutritionalScore) AS AvgNutritionalScore,
    AVG(rm.ReadinessScore) AS AvgReadinessScore,
    AVG(ps.TotalPoints) AS AvgPerformance
FROM Player p
JOIN Team t ON p.TeamID = t.TeamID
JOIN WellnessIndex wi ON p.PlayerID = wi.PlayerID
JOIN NutritionLog nl ON p.PlayerID = nl.PlayerID AND DATE(wi.Date) = nl.Date
JOIN RecoveryMetrics rm ON p.PlayerID = rm.PlayerID AND DATE(wi.Date) = rm.Date
JOIN PlayerStats ps ON p.PlayerID = ps.PlayerID
JOIN Match m ON ps.MatchID = m.MatchID
WHERE wi.Date >= DATE_SUB(m.MatchDate, INTERVAL 1 DAY)
    AND wi.Date <= m.MatchDate
GROUP BY p.PlayerID, p.Name, t.TeamName
HAVING COUNT(ps.MatchID) >= 3
ORDER BY AvgWellness DESC, AvgPerformance DESC;

-- Query 7: Team strategy effectiveness using game theory
-- Analyze team strategies and their success rates
SELECT 
    t1.TeamName AS Team1,
    t2.TeamName AS Team2,
    gtm.Team1Strategy,
    gtm.Team2Strategy,
    gtm.PredictedOutcome,
    CASE WHEN m.WinnerTeamID = m.Team1ID THEN t1.TeamName
         WHEN m.WinnerTeamID = m.Team2ID THEN t2.TeamName
         ELSE 'Tie' END AS ActualWinner,
    gtm.SuccessProbability,
    CASE WHEN gtm.PredictedOutcome LIKE CONCAT('%', 
         CASE WHEN m.WinnerTeamID = m.Team1ID THEN t1.TeamName
              WHEN m.WinnerTeamID = m.Team2ID THEN t2.TeamName
              ELSE 'Tie' END, '%') THEN 'Correct' ELSE 'Incorrect' 
    END AS PredictionAccuracy
FROM GameTheoryModel gtm
JOIN Match m ON gtm.MatchID = m.MatchID
JOIN Team t1 ON m.Team1ID = t1.TeamID
JOIN Team t2 ON m.Team2ID = t2.TeamID
WHERE m.MatchDate >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
ORDER BY gtm.SuccessProbability DESC;

-- Query 8: Stadium environmental impact on player performance
-- Analyze how stadium conditions affect biometric data and performance
SELECT 
    s.StadiumName,
    s.City,
    AVG(m.Temperature) AS AvgTemperature,
    AVG(m.Humidity) AS AvgHumidity,
    AVG(bd.HeartRate) AS AvgHeartRate,
    AVG(bd.FatigueIndex) AS AvgFatigueIndex,
    AVG(bd.HydrationLevel) AS AvgHydrationLevel,
    AVG(ps.TotalPoints) AS AvgPlayerPerformance,
    COUNT(m.MatchID) AS TotalMatches
FROM Stadium s
JOIN Match m ON s.StadiumID = m.StadiumID
JOIN BiometricData bd ON m.MatchID = bd.MatchID
JOIN PlayerStats ps ON m.MatchID = ps.MatchID AND bd.PlayerID = ps.PlayerID
WHERE m.Temperature IS NOT NULL AND m.Humidity IS NOT NULL
GROUP BY s.StadiumID, s.StadiumName, s.City
HAVING COUNT(m.MatchID) >= 5
ORDER BY AvgPlayerPerformance DESC, AvgFatigueIndex ASC;

-- Query 9: Comprehensive team ranking with multiple metrics
-- Advanced team ranking considering multiple performance indicators
SELECT 
    t.TeamName,
    ts.Points AS LeaguePoints,
    ts.Rank AS CurrentRank,
    AVG(ps.TotalPoints) AS AvgPlayerPoints,
    AVG(fe.SentimentScore) AS AvgFanSentiment,
    AVG(bd.FatigueIndex) AS AvgTeamFatigue,
    COUNT(ih.InjuryID) AS TotalInjuries,
    AVG(ra.InjuryRiskScore) AS AvgInjuryRisk,
    SUM(s.Amount) AS TotalSponsorshipValue,
    -- Composite score calculation
    (ts.Points * 0.4 + 
     AVG(ps.TotalPoints) * 0.3 + 
     AVG(fe.SentimentScore) * 0.1 + 
     (100 - AVG(bd.FatigueIndex)) * 0.1 + 
     (100 - AVG(ra.InjuryRiskScore)) * 0.1) AS CompositeScore
FROM Team t
JOIN TeamStats ts ON t.TeamID = ts.TeamID
JOIN Player p ON t.TeamID = p.TeamID
JOIN PlayerStats ps ON p.PlayerID = ps.PlayerID
LEFT JOIN FanEngagement fe ON t.TeamID = fe.TeamID
LEFT JOIN BiometricData bd ON p.PlayerID = bd.PlayerID
LEFT JOIN InjuryHistory ih ON p.PlayerID = ih.PlayerID
LEFT JOIN RiskAssessment ra ON p.PlayerID = ra.PlayerID
LEFT JOIN Sponsorship s ON t.TeamID = s.TeamID
WHERE ts.SeasonID = (SELECT MAX(SeasonID) FROM Season)
GROUP BY t.TeamID, t.TeamName, ts.Points, ts.Rank
ORDER BY CompositeScore DESC;

-- Query 10: Touch detection sensor performance analysis
-- Monitor sensor reliability and accuracy
SELECT 
    sd.SensorType,
    sd.SensorLocation,
    COUNT(*) AS TotalReadings,
    AVG(sd.BatteryLevel) AS AvgBatteryLevel,
    AVG(sd.SignalStrength) AS AvgSignalStrength,
    SUM(CASE WHEN sd.CalibrationStatus = 'Calibrated' THEN 1 ELSE 0 END) AS CalibratedReadings,
    SUM(CASE WHEN sd.CalibrationStatus = 'Faulty' THEN 1 ELSE 0 END) AS FaultyReadings,
    ROUND((SUM(CASE WHEN sd.CalibrationStatus = 'Calibrated' THEN 1 ELSE 0 END) * 100.0 / COUNT(*)), 2) AS ReliabilityPercentage,
    AVG(te.SensorConfidence) AS AvgTouchConfidence
FROM SensorData sd
LEFT JOIN TouchEvents te ON sd.MatchID = te.MatchID
WHERE sd.SensorType IN ('Pressure', 'Proximity', 'Motion')
GROUP BY sd.SensorType, sd.SensorLocation
ORDER BY ReliabilityPercentage DESC, AvgTouchConfidence DESC;
"""

# Save the complex queries to a file
with open('ProKabaddi_Advanced_Queries.sql', 'w') as f:
    f.write(sample_queries)

print("✅ Generated Advanced SQL Queries file:")
print("- 10 complex queries demonstrating database functionality")
print("- Queries cover all 6 innovative features")
print("- Include JOINs, subqueries, aggregation, and advanced analytics")
print("- File saved as: ProKabaddi_Advanced_Queries.sql")

# Create a summary CSV of all database tables
import pandas as pd

tables_summary = {
    'Table_Name': [
        'Stadium', 'Season', 'Team', 'Coach', 'Player', 'Match', 'Referee', 'TeamStats', 'PlayerStats', 'Sponsorship',
        'BiometricData', 'PlayerHealth', 'InjuryHistory', 'RiskAssessment', 'MovementAnalysis', 
        'TouchEvents', 'SensorData', 'DigitalReferee', 'FanEngagement', 'SocialMetrics', 'ViewerAnalytics',
        'PerformancePrediction', 'TrainingMetrics', 'GameTheoryModel', 'NutritionLog', 'RecoveryMetrics', 'WellnessIndex'
    ],
    'Category': [
        'Core', 'Core', 'Core', 'Core', 'Core', 'Core', 'Core', 'Core', 'Core', 'Core',
        'Biometric', 'Biometric', 'Injury Prediction', 'Injury Prediction', 'Injury Prediction',
        'Touch Detection', 'Touch Detection', 'Touch Detection', 'Fan Analytics', 'Fan Analytics', 'Fan Analytics',
        'Performance Prediction', 'Performance Prediction', 'Performance Prediction', 'Nutrition/Recovery', 'Nutrition/Recovery', 'Nutrition/Recovery'
    ],
    'Innovation_Level': [
        'Enhanced', 'Enhanced', 'Enhanced', 'Enhanced', 'Enhanced', 'Enhanced', 'Enhanced', 'Enhanced', 'Enhanced', 'Enhanced',
        'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New', 'New'
    ],
    'Estimated_Records': [
        50, 15, 12, 15, 300, 500, 25, 180, 6000, 100,
        15000, 1500, 200, 1000, 8000, 3000, 1500, 800, 2000, 1000, 500, 1500, 2000, 200, 3000, 1500, 1500
    ]
}

df = pd.DataFrame(tables_summary)
df.to_csv('ProKabaddi_Database_Summary.csv', index=False)

total_records = df['Estimated_Records'].sum()
print(f"\n📊 Database Summary:")
print(f"- Total Tables: {len(df)} tables")
print(f"- Estimated Total Records: {total_records:,}")
print(f"- New Innovative Tables: {len(df[df['Innovation_Level'] == 'New'])}")
print(f"- Enhanced Existing Tables: {len(df[df['Innovation_Level'] == 'Enhanced'])}")
print("- Summary saved as: ProKabaddi_Database_Summary.csv")