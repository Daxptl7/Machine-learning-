
# Generate Touch Detection System Data
# Part 8: TouchEvents, SensorData, DigitalReferee

import random
from datetime import datetime, timedelta

touch_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 8: ADVANCED TOUCH DETECTION SYSTEM
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- TOUCH EVENTS DATA (2000 records)
-- =============================================

INSERT INTO TouchEvents (TouchID, MatchID, PlayerID, TargetPlayerID, Timestamp, TouchType, ContactForce, ContactDuration, BodyPartTouched, ValidTouch, SensorConfidence, RefereeDecision, VideoReviewRequired) VALUES\n"""

touch_types = ['Valid_Tag', 'Invalid_Tag', 'Self_Out', 'Line_Touch']
body_parts = ['Hand', 'Arm', 'Shoulder', 'Back', 'Chest', 'Leg', 'Foot', 'Head']
referee_decisions = ['Agreed', 'Disagreed', 'Under_Review']

touch_id = 1
# Generate touch events for first 200 matches (10 touches per match)
for match_id in range(1, 201):
    for _ in range(10):
        player_id = random.randint(1, 300)
        target_player_id = random.randint(1, 300)
        while target_player_id == player_id:
            target_player_id = random.randint(1, 300)
        
        touch_type = random.choice(touch_types)
        force = round(random.uniform(50, 500), 2)  # Newtons
        duration = round(random.uniform(0.05, 0.8), 3)  # seconds
        body_part = random.choice(body_parts)
        valid = 1 if touch_type == 'Valid_Tag' else 0
        confidence = round(random.uniform(75, 99.5), 2)
        decision = random.choice(referee_decisions)
        video_review = 1 if decision == 'Under_Review' else 0
        
        touch_sql += f"({touch_id}, {match_id}, {player_id}, {target_player_id}, NOW(), '{touch_type}', {force}, {duration}, '{body_part}', {valid}, {confidence}, '{decision}', {video_review})"
        
        if touch_id < 2000:
            touch_sql += ",\n"
        else:
            touch_sql += ";\n"
        
        touch_id += 1
        
        if touch_id > 2000:
            break
    
    if touch_id > 2000:
        break

# Sensor Data
touch_sql += """
-- =============================================
-- SENSOR DATA (800 records)
-- =============================================

INSERT INTO SensorData (SensorID, MatchID, SensorType, SensorLocation, RawData, ProcessedData, CalibrationStatus, BatteryLevel, SignalStrength, LastMaintenanceDate) VALUES\n"""

sensor_types = ['Pressure', 'Proximity', 'Motion', 'Temperature', 'Camera']
locations = [
    'Left_Wrist', 'Right_Wrist', 'Left_Ankle', 'Right_Ankle',
    'Court_Corner_1', 'Court_Corner_2', 'Court_Corner_3', 'Court_Corner_4',
    'Midline_Left', 'Midline_Right', 'Lobby_Entry', 'Lobby_Exit'
]
calibration_statuses = ['Calibrated', 'Needs_Calibration', 'Faulty']

sensor_id = 1
# 4 sensors per match for first 200 matches
for match_id in range(1, 201):
    for _ in range(4):
        sensor_type = random.choice(sensor_types)
        location = random.choice(locations)
        
        # Generate JSON data
        raw_reading = random.randint(100, 999)
        processed_reading = raw_reading * random.uniform(0.9, 1.1)
        raw_data = '{"reading": ' + str(raw_reading) + ', "timestamp": "' + datetime.now().isoformat() + '"}'
        processed_data = '{"value": ' + str(round(processed_reading, 2)) + ', "filtered": true}'
        
        calibration = random.choice(calibration_statuses)
        battery = random.randint(45, 100)
        signal = round(random.uniform(75, 100), 2)
        
        days_ago = random.randint(1, 90)
        maintenance_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d %H:%M:%S')
        
        touch_sql += f"({sensor_id}, {match_id}, '{sensor_type}', '{location}', '{raw_data}', '{processed_data}', '{calibration}', {battery}, {signal}, '{maintenance_date}')"
        
        if sensor_id < 800:
            touch_sql += ",\n"
        else:
            touch_sql += ";\n"
        
        sensor_id += 1
        
        if sensor_id > 800:
            break
    
    if sensor_id > 800:
        break

# Digital Referee Data
touch_sql += """
-- =============================================
-- DIGITAL REFEREE DATA (600 records)
-- =============================================

INSERT INTO DigitalReferee (DecisionID, MatchID, Timestamp, DecisionType, AIDecision, ConfidenceLevel, HumanRefereeDecision, FinalDecision, OverrideReason, ProcessingTime) VALUES\n"""

decision_types = ['Touch_Validation', 'Line_Cross', 'Time_Violation', 'Foul_Detection']
ai_decisions = ['Valid Touch', 'Invalid Touch', 'Line Crossed', 'No Violation', 'Foul Detected', 'Fair Play']
override_reasons = [
    'Angle obstruction in camera view',
    'Sensor malfunction detected',
    'Human referee has better perspective',
    'AI confidence below threshold',
    'Multiple conflicting signals',
    None, None, None  # Most times no override
]

decision_id = 1
# 3 decisions per match for first 200 matches
for match_id in range(1, 201):
    for _ in range(3):
        decision_type = random.choice(decision_types)
        ai_decision = random.choice(ai_decisions)
        confidence = round(random.uniform(70, 99), 2)
        
        # Human agrees with AI 85% of the time
        if random.random() < 0.85:
            human_decision = ai_decision
            final_decision = ai_decision
            override = 'NULL'
        else:
            human_decision = random.choice(ai_decisions)
            final_decision = human_decision
            override_text = random.choice([r for r in override_reasons if r is not None])
            override = f"'{override_text}'"
        
        processing_time = round(random.uniform(0.1, 2.5), 3)
        
        touch_sql += f"({decision_id}, {match_id}, NOW(), '{decision_type}', '{ai_decision}', {confidence}, '{human_decision}', '{final_decision}', {override}, {processing_time})"
        
        if decision_id < 600:
            touch_sql += ",\n"
        else:
            touch_sql += ";\n"
        
        decision_id += 1
        
        if decision_id > 600:
            break
    
    if decision_id > 600:
        break

touch_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'TouchEvents' AS TableName, COUNT(*) AS RecordCount FROM TouchEvents;
SELECT 'SensorData' AS TableName, COUNT(*) AS RecordCount FROM SensorData;
SELECT 'DigitalReferee' AS TableName, COUNT(*) AS RecordCount FROM DigitalReferee;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part8_Touch_Detection.sql', 'w', encoding='utf-8') as f:
    f.write(touch_sql)

print("✅ Part 8: Touch Detection System Data Generated")
print("Records: 2000 TouchEvents + 800 SensorData + 600 DigitalReferee = 3400 records")
print("File: PKL_Data_Insert_Part8_Touch_Detection.sql\n")
