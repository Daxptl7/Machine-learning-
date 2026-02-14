
# Generate Performance Prediction Engine Data
# Part 10: PerformancePrediction, TrainingMetrics, GameTheoryModel

import random
from datetime import datetime, timedelta

performance_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 10: PERFORMANCE PREDICTION ENGINE
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- PERFORMANCE PREDICTION DATA (1000 records)
-- =============================================

INSERT INTO PerformancePrediction (PredictionID, PlayerID, MatchID, PredictionDate, PredictedScore, PredictedRaidPoints, PredictedTacklePoints, PredictedPlayingMinutes, InjuryRisk, PerformanceCategory, ModelAccuracy, ActualScore, PredictionError) VALUES\n"""

categories = ['Excellent', 'Good', 'Average', 'Below_Average', 'Poor']

pred_id = 1
# Predictions for players in first 100 matches (10 predictions per match)
for match_id in range(1, 101):
    selected_players = random.sample(range(1, 301), 10)
    
    for player_id in selected_players:
        pred_date = (datetime.now() - timedelta(days=random.randint(1, 300))).strftime('%Y-%m-%d %H:%M:%S')
        
        predicted_raid = round(random.uniform(2, 15), 2)
        predicted_tackle = round(random.uniform(1, 8), 2)
        predicted_score = round(predicted_raid + predicted_tackle, 2)
        predicted_minutes = random.randint(15, 40)
        injury_risk = round(random.uniform(5, 45), 2)
        
        if predicted_score >= 12:
            category = 'Excellent'
        elif predicted_score >= 8:
            category = 'Good'
        elif predicted_score >= 5:
            category = 'Average'
        elif predicted_score >= 3:
            category = 'Below_Average'
        else:
            category = 'Poor'
        
        model_accuracy = round(random.uniform(75, 92), 2)
        
        # Actual score (with some prediction error)
        actual_score = round(predicted_score + random.uniform(-3, 3), 2)
        if actual_score < 0:
            actual_score = 0
        
        prediction_error = round(abs(predicted_score - actual_score), 2)
        
        performance_sql += f"({pred_id}, {player_id}, {match_id}, '{pred_date}', {predicted_score}, {predicted_raid}, {predicted_tackle}, {predicted_minutes}, {injury_risk}, '{category}', {model_accuracy}, {actual_score}, {prediction_error})"
        
        if pred_id < 1000:
            performance_sql += ",\n"
        else:
            performance_sql += ";\n"
        
        pred_id += 1
        
        if pred_id > 1000:
            break
    
    if pred_id > 1000:
        break

# Training Metrics Data
performance_sql += """
-- =============================================
-- TRAINING METRICS DATA (2000 records)
-- =============================================

INSERT INTO TrainingMetrics (TrainingID, PlayerID, Date, SessionType, Duration, IntensityLevel, CaloriesBurned, HeartRateAvg, HeartRateMax, SkillsImprovement, CoachRating, PlayerFeedback) VALUES\n"""

session_types = ['Strength', 'Cardio', 'Skill', 'Recovery', 'Tactical', 'Mixed']
intensity_levels = ['Light', 'Moderate', 'High', 'Maximum']
skills_templates = [
    '{"raiding": "improved", "tackling": "maintained", "agility": "improved"}',
    '{"defense": "excellent", "reaction_time": "improved", "stamina": "good"}',
    '{"coordination": "improved", "speed": "maintained", "power": "excellent"}',
    '{"technique": "refined", "decision_making": "improved", "positioning": "good"}',
    '{"flexibility": "improved", "balance": "excellent", "footwork": "refined"}'
]

feedback_templates = [
    'Feeling strong and ready for next match',
    'Good session, need to work more on defense',
    'Slight fatigue but overall positive',
    'Excellent training, confidence is high',
    'Need more recovery time'
]

training_id = 1
# 6-7 training sessions per player (for 300 players)
for player_id in range(1, 301):
    num_sessions = random.randint(6, 7)
    
    for session in range(num_sessions):
        days_ago = random.randint(1, 180)
        train_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        session_type = random.choice(session_types)
        duration = random.randint(45, 150)  # minutes
        intensity = random.choice(intensity_levels)
        
        if intensity == 'Light':
            calories = random.randint(200, 400)
            hr_avg = random.randint(100, 130)
            hr_max = random.randint(130, 160)
        elif intensity == 'Moderate':
            calories = random.randint(400, 700)
            hr_avg = random.randint(120, 150)
            hr_max = random.randint(150, 175)
        elif intensity == 'High':
            calories = random.randint(700, 1000)
            hr_avg = random.randint(140, 170)
            hr_max = random.randint(170, 190)
        else:  # Maximum
            calories = random.randint(1000, 1500)
            hr_avg = random.randint(160, 180)
            hr_max = random.randint(185, 200)
        
        skills = random.choice(skills_templates)
        coach_rating = round(random.uniform(6.0, 10.0), 1)
        feedback = random.choice(feedback_templates)
        
        performance_sql += f"({training_id}, {player_id}, '{train_date}', '{session_type}', {duration}, '{intensity}', {calories}, {hr_avg}, {hr_max}, '{skills}', {coach_rating}, '{feedback}')"
        
        if training_id < 2000:
            performance_sql += ",\n"
        else:
            performance_sql += ";\n"
        
        training_id += 1
        
        if training_id > 2000:
            break
    
    if training_id > 2000:
        break

# Game Theory Model Data
performance_sql += """
-- =============================================
-- GAME THEORY MODEL DATA (300 records)
-- =============================================

INSERT INTO GameTheoryModel (ModelID, MatchID, Team1Strategy, Team2Strategy, PredictedOutcome, NashEquilibrium, RiskAssessment, SuccessProbability, StrategyEffectiveness, AdaptationRequired, ModelVersion) VALUES\n"""

strategies = [
    '{"formation": "3-3-1", "focus": "aggressive_raiding", "defense": "standard"}',
    '{"formation": "2-4-1", "focus": "strong_defense", "defense": "zone"}',
    '{"formation": "3-2-2", "focus": "balanced", "defense": "man_to_man"}',
    '{"formation": "4-2-1", "focus": "defensive", "defense": "cover_corner"}',
    '{"formation": "2-3-2", "focus": "tactical", "defense": "adaptive"}'
]

model_versions = ['GameTheory-v1.0', 'GameTheory-v1.5', 'GameTheory-v2.0', 'NashEq-v1.2']

model_id = 1
for match_id in range(1, 301):
    team1_strategy = random.choice(strategies)
    team2_strategy = random.choice(strategies)
    
    # Predict winner
    prob_team1 = random.randint(40, 60)
    prob_team2 = 100 - prob_team1
    
    if prob_team1 > prob_team2:
        predicted = 'Team 1 likely to win'
    elif prob_team2 > prob_team1:
        predicted = 'Team 2 likely to win'
    else:
        predicted = 'Close match, could go either way'
    
    nash_eq = '{"team1_optimal": "maintain_aggression", "team2_optimal": "counter_defense", "equilibrium_point": 0.55}'
    risk = '{"team1_risk": ' + str(random.randint(20, 50)) + ', "team2_risk": ' + str(random.randint(20, 50)) + '}'
    success_prob = round(random.uniform(45, 75), 2)
    effectiveness = round(random.uniform(60, 90), 2)
    adaptation = 1 if random.random() < 0.3 else 0
    version = random.choice(model_versions)
    
    performance_sql += f"({model_id}, {match_id}, '{team1_strategy}', '{team2_strategy}', '{predicted}', '{nash_eq}', '{risk}', {success_prob}, {effectiveness}, {adaptation}, '{version}')"
    
    if model_id < 300:
        performance_sql += ",\n"
    else:
        performance_sql += ";\n"
    
    model_id += 1

performance_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'PerformancePrediction' AS TableName, COUNT(*) AS RecordCount FROM PerformancePrediction;
SELECT 'TrainingMetrics' AS TableName, COUNT(*) AS RecordCount FROM TrainingMetrics;
SELECT 'GameTheoryModel' AS TableName, COUNT(*) AS RecordCount FROM GameTheoryModel;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part10_Performance_Prediction.sql', 'w', encoding='utf-8') as f:
    f.write(performance_sql)

print("✅ Part 10: Performance Prediction Engine Data Generated")
print("Records: 1000 PerformancePrediction + 2000 TrainingMetrics + 300 GameTheoryModel = 3300 records")
print("File: PKL_Data_Insert_Part10_Performance_Prediction.sql\n")
