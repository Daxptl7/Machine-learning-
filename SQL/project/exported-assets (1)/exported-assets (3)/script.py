
# Generate remaining innovative feature tables data
# Part 7: Injury Prediction System (InjuryHistory, RiskAssessment, MovementAnalysis)

import random
from datetime import datetime, timedelta

injury_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 7: INJURY PREDICTION SYSTEM
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- INJURY HISTORY DATA (200 records)
-- =============================================

INSERT INTO InjuryHistory (InjuryID, PlayerID, InjuryDate, InjuryType, BodyPart, Severity, RecoveryTime, Treatment, CausedByPlayerID, PreventionScore, ReturnToPlayDate) VALUES\n"""

injury_types = [
    'Muscle Strain', 'Ligament Tear', 'Ankle Sprain', 'Knee Injury', 'Shoulder Injury',
    'Hamstring Pull', 'Groin Strain', 'Concussion', 'Finger Fracture', 'Wrist Sprain',
    'Back Pain', 'Thigh Contusion', 'Calf Strain', 'Hip Flexor', 'Achilles Tendinitis'
]

body_parts = ['Knee', 'Ankle', 'Shoulder', 'Back', 'Wrist', 'Foot', 'Neck', 'Arm', 'Chest', 'Head']
severities = ['Minor', 'Moderate', 'Major', 'Severe']
treatments = [
    'Physiotherapy and rest',
    'Ice therapy and compression',
    'Surgery followed by rehabilitation',
    'Rest and pain management',
    'Strengthening exercises',
    'Anti-inflammatory medication',
    'Complete rest for 2 weeks',
    'Rehabilitation program',
    'Surgery and 3 months recovery'
]

injury_id = 1
# 200 injuries across players
for _ in range(200):
    player_id = random.randint(1, 300)
    days_ago = random.randint(30, 1000)
    injury_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
    
    injury_type = random.choice(injury_types)
    body_part = random.choice(body_parts)
    severity = random.choice(severities)
    recovery_time = random.randint(7, 120)  # days
    treatment = random.choice(treatments)
    
    # 30% chance injury caused by another player
    caused_by = random.randint(1, 300) if random.random() < 0.3 else 'NULL'
    prevention_score = round(random.uniform(30, 90), 2)
    
    return_date = (datetime.strptime(injury_date, '%Y-%m-%d') + timedelta(days=recovery_time)).strftime('%Y-%m-%d')
    
    injury_sql += f"({injury_id}, {player_id}, '{injury_date}', '{injury_type}', '{body_part}', '{severity}', {recovery_time}, '{treatment}', {caused_by}, {prevention_score}, '{return_date}')"
    
    if injury_id < 200:
        injury_sql += ",\n"
    else:
        injury_sql += ";\n"
    
    injury_id += 1

# Risk Assessment Data
injury_sql += """
-- =============================================
-- RISK ASSESSMENT DATA (400 records)
-- =============================================

INSERT INTO RiskAssessment (AssessmentID, PlayerID, Date, InjuryRiskScore, RiskFactors, RecommendedActions, AssessmentAlgorithm, AccuracyScore, ModelVersion) VALUES\n"""

algorithms = ['ML-v1.0', 'ML-v1.2', 'ML-v2.0', 'DeepLearning-v1', 'RandomForest-v2']
risk_factors_templates = [
    '{"fatigue": "high", "previous_injuries": 2, "workload": "excessive"}',
    '{"age": 35, "recovery_incomplete": true, "training_intensity": "high"}',
    '{"muscle_imbalance": true, "flexibility": "low", "biomechanics": "poor"}',
    '{"match_frequency": "high", "rest_insufficient": true, "stress": "high"}',
    '{"previous_same_injury": true, "conditioning": "poor", "technique": "faulty"}'
]

actions_templates = [
    'Reduce training load by 30%, focus on recovery',
    'Complete rehabilitation program before next match',
    'Implement preventive exercises and stretching routine',
    'Monitor closely, consider rest period',
    'Consult sports medicine specialist immediately'
]

assess_id = 1
for _ in range(400):
    player_id = random.randint(1, 300)
    days_ago = random.randint(1, 180)
    assess_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
    
    risk_score = round(random.uniform(15, 95), 2)
    risk_factors = random.choice(risk_factors_templates)
    actions = random.choice(actions_templates)
    algorithm = random.choice(algorithms)
    accuracy = round(random.uniform(75, 95), 2)
    version = algorithm
    
    injury_sql += f"({assess_id}, {player_id}, '{assess_date}', {risk_score}, '{risk_factors}', '{actions}', '{algorithm}', {accuracy}, '{version}')"
    
    if assess_id < 400:
        injury_sql += ",\n"
    else:
        injury_sql += ";\n"
    
    assess_id += 1

# Movement Analysis Data
injury_sql += """
-- =============================================
-- MOVEMENT ANALYSIS DATA (1500 records)
-- =============================================

INSERT INTO MovementAnalysis (AnalysisID, PlayerID, MatchID, Timestamp, MovementType, Velocity, Acceleration, ImpactForce, MovementEfficiency, RiskIndicator) VALUES\n"""

movement_types = ['Sprint', 'Tackle', 'Raid', 'Jump', 'Dodge', 'Other']

analysis_id = 1
# Generate movement data for first 150 matches
for match_id in range(1, 151):
    # 10 movements per match
    num_movements = 10
    selected_players = random.sample(range(1, 301), num_movements)
    
    for player_id in selected_players:
        movement_type = random.choice(movement_types)
        velocity = round(random.uniform(15.0, 35.0), 2)  # km/h
        acceleration = round(random.uniform(2.0, 8.0), 2)  # m/s²
        impact_force = round(random.uniform(200, 1500), 2)  # Newtons
        efficiency = round(random.uniform(60, 98), 2)
        risk_indicator = 1 if impact_force > 1200 or efficiency < 70 else 0
        
        injury_sql += f"({analysis_id}, {player_id}, {match_id}, NOW(), '{movement_type}', {velocity}, {acceleration}, {impact_force}, {efficiency}, {risk_indicator})"
        
        if analysis_id < 1500:
            injury_sql += ",\n"
        else:
            injury_sql += ";\n"
        
        analysis_id += 1
        
        if analysis_id > 1500:
            break
    
    if analysis_id > 1500:
        break

injury_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'InjuryHistory' AS TableName, COUNT(*) AS RecordCount FROM InjuryHistory;
SELECT 'RiskAssessment' AS TableName, COUNT(*) AS RecordCount FROM RiskAssessment;
SELECT 'MovementAnalysis' AS TableName, COUNT(*) AS RecordCount FROM MovementAnalysis;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part7_Injury_Prediction.sql', 'w', encoding='utf-8') as f:
    f.write(injury_sql)

print("✅ Part 7: Injury Prediction System Data Generated")
print("Records: 200 InjuryHistory + 400 RiskAssessment + 1500 MovementAnalysis = 2100 records")
print("File: PKL_Data_Insert_Part7_Injury_Prediction.sql\n")
