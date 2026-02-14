
# Generate innovative feature data - Part 6: Biometric & Health Data
import random
from datetime import datetime, timedelta

biometric_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 6: INNOVATIVE FEATURES - BIOMETRIC & HEALTH
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- BIOMETRIC DATA (3000 records - real-time monitoring)
-- =============================================

INSERT INTO BiometricData (BiometricID, PlayerID, MatchID, Timestamp, HeartRate, BloodPressure, OxygenSaturation, CoreTemperature, StressLevel, FatigueIndex, HydrationLevel) VALUES\n"""

bio_id = 1
stress_levels = ['Low', 'Medium', 'High', 'Critical']

# Generate biometric data for first 200 matches (multiple readings per player per match)
for match_id in range(1, 201):
    # Select 10-12 players per match
    num_players = random.randint(10, 12)
    selected_players = random.sample(range(1, 301), num_players)
    
    # 3-5 readings per player during match
    for player_id in selected_players:
        num_readings = random.randint(3, 5)
        for reading in range(num_readings):
            # Generate timestamp during match (40 minute match)
            minutes_elapsed = reading * (40 // num_readings) + random.randint(0, 5)
            
            heart_rate = random.randint(110, 185)
            systolic = random.randint(110, 145)
            diastolic = random.randint(70, 95)
            bp = f"{systolic}/{diastolic}"
            oxygen = round(random.uniform(94.0, 99.5), 2)
            temp = round(random.uniform(36.8, 38.2), 2)
            stress = random.choice(stress_levels)
            fatigue = round(random.uniform(20, 85), 2)
            hydration = round(random.uniform(60, 95), 2)
            
            biometric_sql += f"({bio_id}, {player_id}, {match_id}, DATE_ADD(NOW(), INTERVAL -{random.randint(1, 300)} DAY), {heart_rate}, '{bp}', {oxygen}, {temp}, '{stress}', {fatigue}, {hydration})"
            
            if bio_id < 3000:
                biometric_sql += ",\n"
            else:
                biometric_sql += ";\n"
            
            bio_id += 1
            
            if bio_id > 3000:
                break
        if bio_id > 3000:
            break
    if bio_id > 3000:
        break

biometric_sql += """
-- =============================================
-- PLAYER HEALTH DATA (500 records)
-- =============================================

INSERT INTO PlayerHealth (HealthID, PlayerID, Date, OverallFitnessScore, InjuryStatus, MedicalClearance, LastCheckupDate, DoctorNotes, BMI, BodyFatPercentage) VALUES\n"""

injury_statuses = ['Healthy', 'Minor Injury', 'Major Injury', 'Recovering']
health_id = 1

# Generate health records for all 300 players with some having multiple entries
for player_id in range(1, 301):
    # Some players have more health checkups than others
    num_checkups = random.randint(1, 3)
    for checkup in range(num_checkups):
        days_ago = random.randint(1, 365)
        date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        fitness_score = round(random.uniform(60, 98), 2)
        injury_status = random.choice(injury_statuses)
        medical_clearance = 1 if injury_status in ['Healthy', 'Recovering'] else 0
        last_checkup = (datetime.now() - timedelta(days=random.randint(1, 90))).strftime('%Y-%m-%d')
        bmi = round(random.uniform(20, 28), 2)
        body_fat = round(random.uniform(8, 18), 2)
        
        doctor_notes = f"Player fitness: {fitness_score:.1f}. Status: {injury_status}."
        
        biometric_sql += f"({health_id}, {player_id}, '{date}', {fitness_score}, '{injury_status}', {medical_clearance}, '{last_checkup}', '{doctor_notes}', {bmi}, {body_fat})"
        
        if health_id < 500:
            biometric_sql += ",\n"
        else:
            biometric_sql += ";\n"
        
        health_id += 1
        
        if health_id > 500:
            break
    if health_id > 500:
        break

biometric_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'BiometricData' AS TableName, COUNT(*) AS RecordCount FROM BiometricData;
SELECT 'PlayerHealth' AS TableName, COUNT(*) AS RecordCount FROM PlayerHealth;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part6_Biometric_Health.sql', 'w', encoding='utf-8') as f:
    f.write(biometric_sql)

print("✅ Part 6: Biometric & Health Data Generated")
print("Records: 3000 BiometricData + 500 PlayerHealth = 3500 records")
print("File: PKL_Data_Insert_Part6_Biometric_Health.sql\n")
