-- select distinct p.name , wi.PhysicalWellness ,wi.date 
-- from Player p join WellnessIndex wi on p.playerid=wi.PlayerID
-- where wi.PhysicalWellness>80 and wi.MentalWellness>80;

-- select m.SeasonID,m.MatchDate,m.WinnerTeamID,m.MatchDuration , va.ViewingPlatform,va.ViewerCount,va.AverageViewTime,t.TeamName
-- from MatchDATA m join ViewerAnalytics va on m.MatchID=va.MatchID left join Team t on m.Team1ID=t.TeamID 

-- SELECT s.Year, SUM(sp.Amount) AS TotalSponsored, COUNT(*) AS Deals
-- FROM Sponsorship sp
-- JOIN Season s ON sp.SeasonID = s.SeasonID
-- GROUP BY s.SeasonID, s.Year
-- ORDER BY s.Year;

-- 2: Analyze Health Status Trends by Player
SELECT 
    p.PlayerID,
    p.Name,
    ph.*,
    bd.HeartRate,
    AVG(bd.HeartRate) OVER (PARTITION BY p.PlayerID ORDER BY bd.timestamp ROWS BETWEEN 10 PRECEDING AND CURRENT ROW) AS Avg_HeartRate_Last10
FROM Player p
JOIN PlayerHealth ph ON p.PlayerID = ph.PlayerID
LEFT JOIN BiometricData bd ON p.PlayerID = bd.PlayerID
WHERE ph.InjuryStatus IN ('Healthy', 'Major injury', 'Recovering')
ORDER BY p.PlayerID, bd.Timestamp DESC;
-- Analyze Health Status Trends by Player
-- movement analyisis
-- Movement Analysis - Anomalous Patterns Detection
SELECT 
    p.PlayerID,
	p.name,
	ma.*,
    ih.PreventionScore
FROM Player p
JOIN MovementAnalysis ma ON p.PlayerID = ma.PlayerID
LEFT JOIN InjuryHistory ih ON p.PlayerID = ih.PlayerID
WHERE ma.MovementEfficiency > 60
ORDER BY ma.MovementEfficiency DESC, ma.Timestamp DESC;



-- Injury Prevention Recommendations by Position
SELECT 
    p.PlayerID,
    p.name,
    p.PlayingPosition,
    COUNT(ih.InjuryID) AS Injury_Count,
    ih.InjuryType,
    ih.PreventionScore,
    ra.RecommendedActions,
    ra.RiskFactors
FROM Player p
LEFT JOIN InjuryHistory ih ON p.PlayerID = ih.PlayerID
LEFT JOIN RiskAssessment ra ON p.PlayerID = ra.PlayerID
GROUP BY p.PlayerID, p.name, p.PlayingPosition, ih.InjuryType, ih.PreventionScore, ra.RecommendedActions, ra.RiskFactors
HAVING Injury_Count > 0
ORDER BY p.PlayingPosition, Injury_Count DESC;



-- Advanched touch setection system
-- 
SELECT 
    te.TouchID,
    p.PlayerID,
    p.Name,
    te.Timestamp,
    te.ContactForce,
    te.ContactDuration,
    te.SensorConfidence
FROM TouchEvents te
JOIN Player p ON te.PlayerID = p.PlayerID
WHERE te.Timestamp >= NOW() - INTERVAL 1 HOUR
    AND te.SensorConfidence > 85
ORDER BY te.Timestamp DESC;

-- 4. Fan Engagement Analytics

SELECT 
    fe.EngagementID,
    fe.Timestamp,
    fe.SentimentScore,
    fe.EngagementType,
    COUNT(fe.EngagementID) AS Interaction_Count,
    AVG(fe.SentimentScore) AS Avg_Sentiment,
    sm.Platform,
    sm.Mentions,
    sm.Likes,
    sm.Shares,
    sm.TrendingScore,
    sm.SentimentAnalysis
FROM FanEngagement fe
LEFT JOIN SocialMetrics sm ON fe.EngagementID = sm.MetricID
WHERE fe.EngagementDate >= NOW() - INTERVAL 1 DAY
GROUP BY fe.EngagementID, fe.Timestamp, fe.SentimentScore, fe.EngagementType, sm.Platform, sm.like, sm.InfluencerEngagement
ORDER BY fe.Timestamp DESC;


-- 2: Cross-Platform Viewer Behavior Analysis
SELECT 
    va.ViewerID,
    va.ViewingPlatform,
    COUNT(va.ViewerID) AS Total_Viewers,
    AVG(va.AverageViewTime) AS Avg_Watch_Duration,
    SUM(va.PeakViewers) AS Total_Peak_Viewers,
    va.DropOffPoints,
    fe.EngagementType,
    fe.SentimentScore
FROM ViewerAnalytics va
LEFT JOIN FanEngagement fe ON va.MatchID = fe.MatchID
GROUP BY va.ViewerID, va.ViewingPlatform, va.DropOffPoints, fe.EngagementType, fe.SentimentScore
ORDER BY Total_Peak_Viewers DESC;

select * from ViewerAnalytics;

-- 1: Player Performance Forecasting
SELECT 
    pp.*,
    tm.IntensityLevel,
    tm.Duration,
    tm.SkillsImprovement,
    tm.Date
FROM PerformancePrediction pp
JOIN Player p ON pp.PlayerID = p.PlayerID
JOIN TrainingMetrics tm ON p.PlayerID = tm.PlayerID
WHERE pp.ModelAccuracy > 75
ORDER BY pp.PredictedScore DESC, pp.ModelAccuracy DESC;


-- Query 2: Game Theory Strategic Decision Optimization
SELECT 
    gtm.ModelID,
    gtm.PredictedOutcome,
    gtm.Team1Strategy,
    gtm.SuccessProbability,
    gtm.AdaptationRequired,
    gtm.PredictedOutcome,
    p.PlayerID,
    p.Name,
    tm.TrainingID,
    tm.SkillsImprovement
FROM GameTheoryModel gtm
LEFT JOIN Player p ON gtm.MatchID = p.PlayerID
LEFT JOIN TrainingMetrics tm ON p.PlayerID = tm.PlayerID
WHERE gtm.SuccessProbability > 70
ORDER BY gtm.SuccessProbability DESC, gtm.PredictedOutcome;

select * from GameTheoryModel;

-- 6. Nutrition & Recovery Tracking
--  1: Detailed Nutritional Intake Analysis

SELECT 
    nl.NutritionID,
    p.PlayerID,
    p.Name,
    nl.Calories,
    nl.Protein,
    nl.Carbohydrates,
    nl.Fats,
    nl.Supplements,
    nl.Date,
    AVG(nl.Calories) OVER (PARTITION BY p.PlayerID ORDER BY nl.Date ROWS BETWEEN 7 PRECEDING AND CURRENT ROW) AS Avg_Calories_7Days
FROM NutritionLog nl
JOIN Player p ON nl.PlayerID = p.PlayerID
WHERE nl.Date >= NOW() - INTERVAL 30 DAY
ORDER BY p.PlayerID, nl.Date DESC;

-- Digital Referee AI Decision Confidence Scoring
 SELECT 
    dr.DecisionID,
    te.TouchID,
    p.PlayerID,
    p.Name,
    dr.AIDecision,
    dr.ConfidenceLevel,
    dr.HumanRefereeDecision,
    te.ContactForce,
    te.ContactDuration,
    COUNT(dr.DecisionID) AS Total_Decisions_By_Referee
FROM DigitalReferee dr
JOIN TouchEvents te ON dr.MatchID = te.matchid
JOIN Player p ON te.PlayerID = p.PlayerID
GROUP BY dr.DecisionID, te.TouchID, p.PlayerID, p.Name, dr.AIDecision, dr.ConfidenceLevel, dr.Timestamp, te.ContactForce, te.ContactDuration
HAVING dr.ConfidenceLevel < 75
ORDER BY dr.ConfidenceLevel ASC, dr.Timestamp DESC;
