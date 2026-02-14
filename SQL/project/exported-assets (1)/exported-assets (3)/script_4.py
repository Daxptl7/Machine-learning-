
# Generate Nutrition & Recovery Tracking Data (Final Part)
# Part 11: NutritionLog, RecoveryMetrics, WellnessIndex

import random
from datetime import datetime, timedelta

nutrition_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 11: NUTRITION & RECOVERY TRACKING (FINAL)
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- NUTRITION LOG DATA (2000 records)
-- =============================================

INSERT INTO NutritionLog (NutritionID, PlayerID, Date, MealType, FoodItems, Calories, Protein, Carbohydrates, Fats, Fiber, WaterIntake, Supplements, NutritionalScore) VALUES\n"""

meal_types = ['Breakfast', 'Lunch', 'Dinner', 'Snack', 'Pre_Match', 'Post_Match']
food_templates = [
    '["Oatmeal", "Banana", "Eggs", "Orange Juice"]',
    '["Chicken Breast", "Brown Rice", "Vegetables", "Salad"]',
    '["Fish", "Quinoa", "Broccoli", "Avocado"]',
    '["Protein Shake", "Almonds", "Apple"]',
    '["Pasta", "Lean Beef", "Spinach", "Olive Oil"]',
    '["Greek Yogurt", "Berries", "Granola", "Honey"]'
]

supplement_templates = [
    '["Whey Protein", "Multivitamin", "Omega-3"]',
    '["BCAA", "Creatine", "Vitamin D"]',
    '["Protein Powder", "Zinc", "Magnesium"]',
    '["Pre-workout", "Glutamine", "B-Complex"]',
    '[]'  # No supplements
]

nutrition_id = 1
# 6-7 meals per player (for 300 players)
for player_id in range(1, 301):
    num_meals = random.randint(6, 7)
    
    for meal_num in range(num_meals):
        days_ago = random.randint(1, 90)
        meal_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        meal_type = random.choice(meal_types)
        foods = random.choice(food_templates)
        
        if meal_type in ['Breakfast', 'Snack']:
            calories = random.randint(300, 600)
            protein = round(random.uniform(15, 30), 2)
            carbs = round(random.uniform(40, 80), 2)
            fats = round(random.uniform(10, 25), 2)
        elif meal_type in ['Lunch', 'Dinner']:
            calories = random.randint(600, 1000)
            protein = round(random.uniform(35, 60), 2)
            carbs = round(random.uniform(60, 120), 2)
            fats = round(random.uniform(15, 35), 2)
        else:  # Pre/Post Match
            calories = random.randint(400, 800)
            protein = round(random.uniform(25, 45), 2)
            carbs = round(random.uniform(50, 100), 2)
            fats = round(random.uniform(10, 20), 2)
        
        fiber = round(random.uniform(5, 15), 2)
        water = round(random.uniform(0.5, 2.0), 2)
        supplements = random.choice(supplement_templates)
        nutrition_score = round(random.uniform(65, 95), 2)
        
        nutrition_sql += f"({nutrition_id}, {player_id}, '{meal_date}', '{meal_type}', '{foods}', {calories}, {protein}, {carbs}, {fats}, {fiber}, {water}, '{supplements}', {nutrition_score})"
        
        if nutrition_id < 2000:
            nutrition_sql += ",\n"
        else:
            nutrition_sql += ";\n"
        
        nutrition_id += 1
        
        if nutrition_id > 2000:
            break
    
    if nutrition_id > 2000:
        break

# Recovery Metrics Data
nutrition_sql += """
-- =============================================
-- RECOVERY METRICS DATA (1500 records)
-- =============================================

INSERT INTO RecoveryMetrics (RecoveryID, PlayerID, Date, SleepDuration, SleepQuality, RestingHeartRate, HRV, StressLevel, MuscleRecovery, EnergyLevel, RecoveryActivities, ReadinessScore) VALUES\n"""

sleep_qualities = ['Poor', 'Fair', 'Good', 'Excellent']
stress_levels = ['Low', 'Medium', 'High', 'Very_High']
energy_levels = ['Very_Low', 'Low', 'Medium', 'High', 'Very_High']
recovery_activities = [
    '["Ice Bath", "Massage", "Stretching"]',
    '["Yoga", "Meditation", "Light Cardio"]',
    '["Physiotherapy", "Foam Rolling", "Rest"]',
    '["Swimming", "Massage", "Compression Therapy"]',
    '["Rest", "Hydration", "Nutrition Focus"]'
]

recovery_id = 1
# 5 recovery logs per player
for player_id in range(1, 301):
    num_logs = 5
    
    for log_num in range(num_logs):
        days_ago = random.randint(1, 120)
        rec_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        sleep_duration = round(random.uniform(5.5, 9.5), 2)
        
        if sleep_duration >= 8:
            sleep_quality = random.choice(['Good', 'Excellent'])
        elif sleep_duration >= 7:
            sleep_quality = random.choice(['Fair', 'Good'])
        else:
            sleep_quality = random.choice(['Poor', 'Fair'])
        
        resting_hr = random.randint(45, 75)
        hrv = random.randint(40, 100)  # ms
        stress = random.choice(stress_levels)
        muscle_recovery = round(random.uniform(60, 98), 2)
        energy = random.choice(energy_levels)
        activities = random.choice(recovery_activities)
        
        # Readiness score based on multiple factors
        base_score = 50
        if sleep_quality in ['Good', 'Excellent']:
            base_score += 20
        if stress in ['Low', 'Medium']:
            base_score += 15
        if muscle_recovery > 85:
            base_score += 10
        if energy in ['High', 'Very_High']:
            base_score += 15
        
        readiness = min(round(base_score + random.uniform(-10, 10), 2), 100)
        
        nutrition_sql += f"({recovery_id}, {player_id}, '{rec_date}', {sleep_duration}, '{sleep_quality}', {resting_hr}, {hrv}, '{stress}', {muscle_recovery}, '{energy}', '{activities}', {readiness})"
        
        if recovery_id < 1500:
            nutrition_sql += ",\n"
        else:
            nutrition_sql += ";\n"
        
        recovery_id += 1
        
        if recovery_id > 1500:
            break
    
    if recovery_id > 1500:
        break

# Wellness Index Data
nutrition_sql += """
-- =============================================
-- WELLNESS INDEX DATA (1200 records)
-- =============================================

INSERT INTO WellnessIndex (WellnessID, PlayerID, Date, OverallWellness, PhysicalWellness, MentalWellness, NutritionalWellness, RecoveryWellness, Recommendations, TrendAnalysis, AlertFlags) VALUES\n"""

recommendation_templates = [
    '{"action": "Increase rest period", "priority": "high", "timeline": "immediate"}',
    '{"action": "Optimize nutrition intake", "priority": "medium", "timeline": "this week"}',
    '{"action": "Focus on recovery activities", "priority": "medium", "timeline": "next 3 days"}',
    '{"action": "Maintain current routine", "priority": "low", "timeline": "ongoing"}',
    '{"action": "Consult sports psychologist", "priority": "high", "timeline": "within 48 hours"}'
]

trend_templates = [
    '{"trend": "improving", "rate": "steady", "projection": "positive"}',
    '{"trend": "declining", "rate": "slow", "projection": "needs attention"}',
    '{"trend": "stable", "rate": "constant", "projection": "maintain"}',
    '{"trend": "fluctuating", "rate": "variable", "projection": "monitor closely"}'
]

alert_templates = [
    '[]',  # No alerts
    '[]',
    '[]',
    '["low_sleep_quality"]',
    '["high_stress_level"]',
    '["declining_performance"]',
    '["insufficient_recovery"]'
]

wellness_id = 1
# 4 wellness assessments per player
for player_id in range(1, 301):
    num_assessments = 4
    
    for assessment_num in range(num_assessments):
        days_ago = random.randint(1, 100)
        wellness_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        physical = round(random.uniform(60, 95), 2)
        mental = round(random.uniform(55, 90), 2)
        nutritional = round(random.uniform(65, 92), 2)
        recovery = round(random.uniform(60, 95), 2)
        
        # Overall is weighted average
        overall = round((physical * 0.3 + mental * 0.25 + nutritional * 0.2 + recovery * 0.25), 2)
        
        recommendations = random.choice(recommendation_templates)
        trend = random.choice(trend_templates)
        alerts = random.choice(alert_templates)
        
        nutrition_sql += f"({wellness_id}, {player_id}, '{wellness_date}', {overall}, {physical}, {mental}, {nutritional}, {recovery}, '{recommendations}', '{trend}', '{alerts}')"
        
        if wellness_id < 1200:
            nutrition_sql += ",\n"
        else:
            nutrition_sql += ";\n"
        
        wellness_id += 1
        
        if wellness_id > 1200:
            break
    
    if wellness_id > 1200:
        break

nutrition_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'NutritionLog' AS TableName, COUNT(*) AS RecordCount FROM NutritionLog;
SELECT 'RecoveryMetrics' AS TableName, COUNT(*) AS RecordCount FROM RecoveryMetrics;
SELECT 'WellnessIndex' AS TableName, COUNT(*) AS RecordCount FROM WellnessIndex;

SET FOREIGN_KEY_CHECKS = 1;

-- =============================================
-- FINAL DATABASE SUMMARY
-- =============================================

SELECT '=== COMPLETE DATABASE RECORD COUNT ===' AS Status;

SELECT 'Core Tables' AS Category, 
    (SELECT COUNT(*) FROM Stadium) + 
    (SELECT COUNT(*) FROM Season) + 
    (SELECT COUNT(*) FROM Team) + 
    (SELECT COUNT(*) FROM Coach) + 
    (SELECT COUNT(*) FROM Referee) AS RecordCount
UNION ALL
SELECT 'Player Data', 
    (SELECT COUNT(*) FROM Player) AS RecordCount
UNION ALL
SELECT 'Match Data', 
    (SELECT COUNT(*) FROM MatchData) AS RecordCount
UNION ALL
SELECT 'Statistics', 
    (SELECT COUNT(*) FROM PlayerStats) + 
    (SELECT COUNT(*) FROM TeamStats) + 
    (SELECT COUNT(*) FROM Sponsorship) AS RecordCount
UNION ALL
SELECT 'Biometric Monitoring', 
    (SELECT COUNT(*) FROM BiometricData) + 
    (SELECT COUNT(*) FROM PlayerHealth) AS RecordCount
UNION ALL
SELECT 'Injury Prediction', 
    (SELECT COUNT(*) FROM InjuryHistory) + 
    (SELECT COUNT(*) FROM RiskAssessment) + 
    (SELECT COUNT(*) FROM MovementAnalysis) AS RecordCount
UNION ALL
SELECT 'Touch Detection', 
    (SELECT COUNT(*) FROM TouchEvents) + 
    (SELECT COUNT(*) FROM SensorData) + 
    (SELECT COUNT(*) FROM DigitalReferee) AS RecordCount
UNION ALL
SELECT 'Fan Analytics', 
    (SELECT COUNT(*) FROM FanEngagement) + 
    (SELECT COUNT(*) FROM SocialMetrics) + 
    (SELECT COUNT(*) FROM ViewerAnalytics) AS RecordCount
UNION ALL
SELECT 'Performance Prediction', 
    (SELECT COUNT(*) FROM PerformancePrediction) + 
    (SELECT COUNT(*) FROM TrainingMetrics) + 
    (SELECT COUNT(*) FROM GameTheoryModel) AS RecordCount
UNION ALL
SELECT 'Nutrition & Recovery', 
    (SELECT COUNT(*) FROM NutritionLog) + 
    (SELECT COUNT(*) FROM RecoveryMetrics) + 
    (SELECT COUNT(*) FROM WellnessIndex) AS RecordCount;

SELECT '=== TOTAL RECORDS IN DATABASE ===' AS Status;
SELECT SUM(RecordCount) AS TotalRecords FROM (
    SELECT COUNT(*) AS RecordCount FROM Stadium
    UNION ALL SELECT COUNT(*) FROM Season
    UNION ALL SELECT COUNT(*) FROM Team
    UNION ALL SELECT COUNT(*) FROM Coach
    UNION ALL SELECT COUNT(*) FROM Referee
    UNION ALL SELECT COUNT(*) FROM Player
    UNION ALL SELECT COUNT(*) FROM MatchData
    UNION ALL SELECT COUNT(*) FROM PlayerStats
    UNION ALL SELECT COUNT(*) FROM TeamStats
    UNION ALL SELECT COUNT(*) FROM Sponsorship
    UNION ALL SELECT COUNT(*) FROM BiometricData
    UNION ALL SELECT COUNT(*) FROM PlayerHealth
    UNION ALL SELECT COUNT(*) FROM InjuryHistory
    UNION ALL SELECT COUNT(*) FROM RiskAssessment
    UNION ALL SELECT COUNT(*) FROM MovementAnalysis
    UNION ALL SELECT COUNT(*) FROM TouchEvents
    UNION ALL SELECT COUNT(*) FROM SensorData
    UNION ALL SELECT COUNT(*) FROM DigitalReferee
    UNION ALL SELECT COUNT(*) FROM FanEngagement
    UNION ALL SELECT COUNT(*) FROM SocialMetrics
    UNION ALL SELECT COUNT(*) FROM ViewerAnalytics
    UNION ALL SELECT COUNT(*) FROM PerformancePrediction
    UNION ALL SELECT COUNT(*) FROM TrainingMetrics
    UNION ALL SELECT COUNT(*) FROM GameTheoryModel
    UNION ALL SELECT COUNT(*) FROM NutritionLog
    UNION ALL SELECT COUNT(*) FROM RecoveryMetrics
    UNION ALL SELECT COUNT(*) FROM WellnessIndex
) AS AllTables;
"""

with open('PKL_Data_Insert_Part11_Nutrition_Recovery_FINAL.sql', 'w', encoding='utf-8') as f:
    f.write(nutrition_sql)

print("✅ Part 11: Nutrition & Recovery Tracking Data Generated (FINAL)")
print("Records: 2000 NutritionLog + 1500 RecoveryMetrics + 1200 WellnessIndex = 4700 records")
print("File: PKL_Data_Insert_Part11_Nutrition_Recovery_FINAL.sql\n")
