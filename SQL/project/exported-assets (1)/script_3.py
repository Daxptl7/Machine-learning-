# Generate Part 2 of SQL script with remaining innovative features
sql_script_part2 = """
-- =============================================
-- INNOVATIVE FEATURE 3: ADVANCED TOUCH DETECTION
-- =============================================

-- TouchEvents Table
CREATE TABLE TouchEvents (
    TouchID INT PRIMARY KEY AUTO_INCREMENT,
    MatchID INT NOT NULL,
    PlayerID INT NOT NULL, -- player who made the touch
    TargetPlayerID INT, -- player who was touched
    Timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    TouchType ENUM('Valid_Tag', 'Invalid_Tag', 'Self_Out', 'Line_Touch') NOT NULL,
    ContactForce DECIMAL(8,2), -- in Newtons
    ContactDuration DECIMAL(6,3), -- in seconds
    BodyPartTouched ENUM('Hand', 'Arm', 'Shoulder', 'Back', 'Chest', 'Leg', 'Foot', 'Head') NOT NULL,
    ValidTouch BOOLEAN NOT NULL,
    SensorConfidence DECIMAL(5,2), -- 0-100% confidence
    RefereeDecision ENUM('Agreed', 'Disagreed', 'Under_Review'),
    VideoReviewRequired BOOLEAN DEFAULT FALSE,
    INDEX idx_match (MatchID),
    INDEX idx_player (PlayerID),
    INDEX idx_timestamp (Timestamp)
);

-- SensorData Table
CREATE TABLE SensorData (
    SensorID INT PRIMARY KEY AUTO_INCREMENT,
    MatchID INT NOT NULL,
    SensorType ENUM('Pressure', 'Proximity', 'Motion', 'Temperature', 'Camera') NOT NULL,
    SensorLocation VARCHAR(100), -- e.g., "Left_Wrist", "Court_Corner_1"
    RawData JSON, -- store raw sensor readings
    ProcessedData JSON, -- processed/filtered data
    CalibrationStatus ENUM('Calibrated', 'Needs_Calibration', 'Faulty') DEFAULT 'Calibrated',
    BatteryLevel INT DEFAULT 100, -- percentage
    SignalStrength DECIMAL(5,2), -- signal quality 0-100
    LastMaintenanceDate DATETIME,
    INDEX idx_match (MatchID),
    INDEX idx_sensor_type (SensorType)
);

-- DigitalReferee Table
CREATE TABLE DigitalReferee (
    DecisionID INT PRIMARY KEY AUTO_INCREMENT,
    MatchID INT NOT NULL,
    Timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    DecisionType ENUM('Touch_Validation', 'Line_Cross', 'Time_Violation', 'Foul_Detection') NOT NULL,
    AIDecision VARCHAR(100),
    ConfidenceLevel DECIMAL(5,2), -- 0-100%
    HumanRefereeDecision VARCHAR(100),
    FinalDecision VARCHAR(100),
    OverrideReason TEXT,
    ProcessingTime DECIMAL(6,3), -- time to make decision in seconds
    INDEX idx_match (MatchID),
    INDEX idx_decision_type (DecisionType)
);

-- =============================================
-- INNOVATIVE FEATURE 4: FAN ENGAGEMENT ANALYTICS
-- =============================================

-- FanEngagement Table
CREATE TABLE FanEngagement (
    EngagementID INT PRIMARY KEY AUTO_INCREMENT,
    MatchID INT NOT NULL,
    TeamID INT,
    PlayerID INT,
    Timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    EngagementType ENUM('Cheer', 'Boo', 'Applause', 'Chant', 'Social_Post', 'Vote') NOT NULL,
    IntensityLevel ENUM('Low', 'Medium', 'High', 'Extreme') NOT NULL,
    SentimentScore DECIMAL(5,2), -- -100 to +100
    NoiseLevel DECIMAL(5,2), -- decibel level
    SocialMediaMentions INT DEFAULT 0,
    LocationZone VARCHAR(50), -- stadium section
    INDEX idx_match (MatchID),
    INDEX idx_team (TeamID),
    INDEX idx_timestamp (Timestamp)
);

-- SocialMetrics Table
CREATE TABLE SocialMetrics (
    MetricID INT PRIMARY KEY AUTO_INCREMENT,
    MatchID INT NOT NULL,
    Platform ENUM('Twitter', 'Instagram', 'Facebook', 'YouTube', 'TikTok') NOT NULL,
    Timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    Mentions INT DEFAULT 0,
    Likes INT DEFAULT 0,
    Shares INT DEFAULT 0,
    Comments INT DEFAULT 0,
    Hashtags JSON, -- store popular hashtags
    SentimentAnalysis JSON, -- sentiment breakdown
    TrendingScore DECIMAL(5,2), -- 0-100 trending level
    InfluencerEngagement INT DEFAULT 0,
    INDEX idx_match (MatchID),
    INDEX idx_platform (Platform),
    INDEX idx_timestamp (Timestamp)
);

-- ViewerAnalytics Table
CREATE TABLE ViewerAnalytics (
    ViewerID INT PRIMARY KEY AUTO_INCREMENT,
    MatchID INT NOT NULL,
    ViewingPlatform ENUM('TV', 'Mobile', 'Web', 'Stadium', 'VR') NOT NULL,
    ViewerCount INT NOT NULL,
    PeakViewers INT,
    AverageViewTime INT, -- minutes
    DropOffPoints JSON, -- timestamp when viewers left
    RegionalBreakdown JSON, -- viewers by region
    AgeGroupBreakdown JSON, -- viewers by age group
    EngagementMetrics JSON, -- platform-specific engagement
    INDEX idx_match (MatchID),
    INDEX idx_platform (ViewingPlatform)
);

-- =============================================
-- INNOVATIVE FEATURE 5: PERFORMANCE PREDICTION ENGINE
-- =============================================

-- PerformancePrediction Table
CREATE TABLE PerformancePrediction (
    PredictionID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    MatchID INT NOT NULL,
    PredictionDate DATETIME DEFAULT CURRENT_TIMESTAMP,
    PredictedScore DECIMAL(6,2),
    PredictedRaidPoints DECIMAL(6,2),
    PredictedTacklePoints DECIMAL(6,2),
    PredictedPlayingMinutes INT,
    InjuryRisk DECIMAL(5,2), -- 0-100%
    PerformanceCategory ENUM('Excellent', 'Good', 'Average', 'Below_Average', 'Poor'),
    ModelAccuracy DECIMAL(5,2),
    ActualScore DECIMAL(6,2), -- filled after match
    PredictionError DECIMAL(6,2), -- difference between predicted and actual
    INDEX idx_player (PlayerID),
    INDEX idx_match (MatchID),
    INDEX idx_prediction_date (PredictionDate)
);

-- TrainingMetrics Table
CREATE TABLE TrainingMetrics (
    TrainingID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    Date DATE NOT NULL,
    SessionType ENUM('Strength', 'Cardio', 'Skill', 'Recovery', 'Tactical', 'Mixed') NOT NULL,
    Duration INT NOT NULL, -- minutes
    IntensityLevel ENUM('Light', 'Moderate', 'High', 'Maximum') NOT NULL,
    CaloriesBurned INT,
    HeartRateAvg INT,
    HeartRateMax INT,
    SkillsImprovement JSON, -- specific skills worked on
    CoachRating DECIMAL(3,1), -- 1-10 rating
    PlayerFeedback TEXT,
    INDEX idx_player (PlayerID),
    INDEX idx_date (Date),
    INDEX idx_session_type (SessionType)
);

-- GameTheoryModel Table
CREATE TABLE GameTheoryModel (
    ModelID INT PRIMARY KEY AUTO_INCREMENT,
    MatchID INT NOT NULL,
    Team1Strategy JSON, -- strategic decisions and formations
    Team2Strategy JSON,
    PredictedOutcome VARCHAR(100),
    NashEquilibrium JSON, -- optimal strategies
    RiskAssessment JSON, -- risk factors for each strategy
    SuccessProbability DECIMAL(5,2), -- 0-100%
    StrategyEffectiveness DECIMAL(5,2),
    AdaptationRequired BOOLEAN DEFAULT FALSE,
    ModelVersion VARCHAR(20),
    INDEX idx_match (MatchID)
);

-- =============================================
-- INNOVATIVE FEATURE 6: NUTRITION & RECOVERY TRACKING
-- =============================================

-- NutritionLog Table
CREATE TABLE NutritionLog (
    NutritionID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    Date DATE NOT NULL,
    MealType ENUM('Breakfast', 'Lunch', 'Dinner', 'Snack', 'Pre_Match', 'Post_Match') NOT NULL,
    FoodItems JSON, -- list of foods consumed
    Calories INT,
    Protein DECIMAL(6,2), -- grams
    Carbohydrates DECIMAL(6,2), -- grams
    Fats DECIMAL(6,2), -- grams
    Fiber DECIMAL(6,2), -- grams
    WaterIntake DECIMAL(6,2), -- liters
    Supplements JSON, -- list of supplements
    NutritionalScore DECIMAL(5,2), -- 0-100 quality score
    INDEX idx_player (PlayerID),
    INDEX idx_date (Date),
    INDEX idx_meal_type (MealType)
);

-- RecoveryMetrics Table
CREATE TABLE RecoveryMetrics (
    RecoveryID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    Date DATE NOT NULL,
    SleepDuration DECIMAL(4,2), -- hours
    SleepQuality ENUM('Poor', 'Fair', 'Good', 'Excellent') NOT NULL,
    RestingHeartRate INT,
    HRV INT, -- Heart Rate Variability
    StressLevel ENUM('Low', 'Medium', 'High', 'Very_High') NOT NULL,
    MuscleRecovery DECIMAL(5,2), -- 0-100% recovered
    EnergyLevel ENUM('Very_Low', 'Low', 'Medium', 'High', 'Very_High') NOT NULL,
    RecoveryActivities JSON, -- massage, ice bath, etc.
    ReadinessScore DECIMAL(5,2), -- 0-100 ready to play
    INDEX idx_player (PlayerID),
    INDEX idx_date (Date)
);

-- WellnessIndex Table
CREATE TABLE WellnessIndex (
    WellnessID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    Date DATE NOT NULL,
    OverallWellness DECIMAL(5,2), -- 0-100 composite score
    PhysicalWellness DECIMAL(5,2), -- fitness, health
    MentalWellness DECIMAL(5,2), -- stress, motivation
    NutritionalWellness DECIMAL(5,2), -- diet quality
    RecoveryWellness DECIMAL(5,2), -- rest, recovery
    Recommendations JSON, -- AI-generated recommendations
    TrendAnalysis JSON, -- wellness trends over time
    AlertFlags JSON, -- any concerning indicators
    INDEX idx_player (PlayerID),
    INDEX idx_date (Date),
    INDEX idx_overall_wellness (OverallWellness)
);

-- =============================================
-- REMAINING CORE TABLES
-- =============================================

-- Referee Table (Enhanced)
CREATE TABLE Referee (
    RefereeID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100) NOT NULL,
    Nationality VARCHAR(50),
    ExperienceYears INT DEFAULT 0,
    MatchID INT,
    LicenseLevel ENUM('Local', 'National', 'International') DEFAULT 'Local',
    RatingScore DECIMAL(3,2), -- 1-10 rating
    LanguagesSpoken JSON,
    INDEX idx_experience (ExperienceYears)
);

-- TeamStats Table (Enhanced)
CREATE TABLE TeamStats (
    StatID INT PRIMARY KEY AUTO_INCREMENT,
    SeasonID INT NOT NULL,
    TeamID INT NOT NULL,
    MatchesPlayed INT DEFAULT 0,
    MatchesWon INT DEFAULT 0,
    MatchesLost INT DEFAULT 0,
    MatchesTied INT DEFAULT 0,
    Points INT DEFAULT 0,
    Rank INT,
    TotalRaidPoints INT DEFAULT 0,
    TotalTacklePoints INT DEFAULT 0,
    AllOutsInflicted INT DEFAULT 0,
    AllOutsConceded INT DEFAULT 0,
    AverageMargin DECIMAL(6,2),
    WinPercentage DECIMAL(5,2),
    INDEX idx_season_team (SeasonID, TeamID),
    INDEX idx_rank (Rank)
);

-- PlayerStats Table (Enhanced)
CREATE TABLE PlayerStats (
    StatID INT PRIMARY KEY AUTO_INCREMENT,
    MatchID INT NOT NULL,
    PlayerID INT NOT NULL,
    RaidPoints INT DEFAULT 0,
    TacklePoints INT DEFAULT 0,
    TotalPoints INT DEFAULT 0,
    SuccessfulRaids INT DEFAULT 0,
    UnsuccessfulRaids INT DEFAULT 0,
    SuccessfulTackles INT DEFAULT 0,
    UnsuccessfulTackles INT DEFAULT 0,
    PlayingMinutes INT DEFAULT 0,
    SuperRaids INT DEFAULT 0, -- raids with 3+ points
    SuperTackles INT DEFAULT 0, -- tackles worth 3+ points
    DoOrDieRaids INT DEFAULT 0,
    BonusPoints INT DEFAULT 0,
    INDEX idx_match_player (MatchID, PlayerID),
    INDEX idx_total_points (TotalPoints)
);

-- Sponsorship Table (Enhanced)
CREATE TABLE Sponsorship (
    SponsorID INT PRIMARY KEY AUTO_INCREMENT,
    SponsorName VARCHAR(100) NOT NULL,
    Industry VARCHAR(50),
    TeamID INT,
    SeasonID INT,
    Amount DECIMAL(15,2),
    SponsorshipType ENUM('Title', 'Official', 'Associate', 'Kit') NOT NULL,
    StartDate DATE,
    EndDate DATE,
    DeliverablesMet BOOLEAN DEFAULT TRUE,
    ROIMetrics JSON,
    INDEX idx_team_season (TeamID, SeasonID),
    INDEX idx_amount (Amount)
);

-- =============================================
-- FOREIGN KEY CONSTRAINTS
-- =============================================

-- Core table constraints
ALTER TABLE Season ADD CONSTRAINT fk_season_winner FOREIGN KEY (WinnerTeamID) REFERENCES Team(TeamID);
ALTER TABLE Team ADD CONSTRAINT fk_team_stadium FOREIGN KEY (HomeStadiumID) REFERENCES Stadium(StadiumID);
ALTER TABLE Team ADD CONSTRAINT fk_team_captain FOREIGN KEY (Captain_PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE Player ADD CONSTRAINT fk_player_team FOREIGN KEY (TeamID) REFERENCES Team(TeamID);
ALTER TABLE Match ADD CONSTRAINT fk_match_season FOREIGN KEY (SeasonID) REFERENCES Season(SeasonID);
ALTER TABLE Match ADD CONSTRAINT fk_match_stadium FOREIGN KEY (StadiumID) REFERENCES Stadium(StadiumID);
ALTER TABLE Match ADD CONSTRAINT fk_match_team1 FOREIGN KEY (Team1ID) REFERENCES Team(TeamID);
ALTER TABLE Match ADD CONSTRAINT fk_match_team2 FOREIGN KEY (Team2ID) REFERENCES Team(TeamID);
ALTER TABLE Match ADD CONSTRAINT fk_match_winner FOREIGN KEY (WinnerTeamID) REFERENCES Team(TeamID);
ALTER TABLE Match ADD CONSTRAINT fk_match_referee FOREIGN KEY (RefereeID) REFERENCES Referee(RefereeID);

-- Biometric monitoring constraints
ALTER TABLE BiometricData ADD CONSTRAINT fk_biometric_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE BiometricData ADD CONSTRAINT fk_biometric_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);
ALTER TABLE PlayerHealth ADD CONSTRAINT fk_health_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);

-- Injury prediction constraints
ALTER TABLE InjuryHistory ADD CONSTRAINT fk_injury_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE InjuryHistory ADD CONSTRAINT fk_injury_caused_by FOREIGN KEY (CausedByPlayerID) REFERENCES Player(PlayerID);
ALTER TABLE RiskAssessment ADD CONSTRAINT fk_risk_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE MovementAnalysis ADD CONSTRAINT fk_movement_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE MovementAnalysis ADD CONSTRAINT fk_movement_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);

-- Touch detection constraints
ALTER TABLE TouchEvents ADD CONSTRAINT fk_touch_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);
ALTER TABLE TouchEvents ADD CONSTRAINT fk_touch_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE TouchEvents ADD CONSTRAINT fk_touch_target FOREIGN KEY (TargetPlayerID) REFERENCES Player(PlayerID);
ALTER TABLE SensorData ADD CONSTRAINT fk_sensor_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);
ALTER TABLE DigitalReferee ADD CONSTRAINT fk_digital_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);

-- Fan engagement constraints
ALTER TABLE FanEngagement ADD CONSTRAINT fk_fan_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);
ALTER TABLE FanEngagement ADD CONSTRAINT fk_fan_team FOREIGN KEY (TeamID) REFERENCES Team(TeamID);
ALTER TABLE FanEngagement ADD CONSTRAINT fk_fan_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE SocialMetrics ADD CONSTRAINT fk_social_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);
ALTER TABLE ViewerAnalytics ADD CONSTRAINT fk_viewer_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);

-- Performance prediction constraints
ALTER TABLE PerformancePrediction ADD CONSTRAINT fk_prediction_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE PerformancePrediction ADD CONSTRAINT fk_prediction_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);
ALTER TABLE TrainingMetrics ADD CONSTRAINT fk_training_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE GameTheoryModel ADD CONSTRAINT fk_gametheory_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);

-- Nutrition & recovery constraints
ALTER TABLE NutritionLog ADD CONSTRAINT fk_nutrition_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE RecoveryMetrics ADD CONSTRAINT fk_recovery_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE WellnessIndex ADD CONSTRAINT fk_wellness_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);

-- Additional core table constraints
ALTER TABLE Coach ADD CONSTRAINT fk_coach_team FOREIGN KEY (TeamID) REFERENCES Team(TeamID);
ALTER TABLE TeamStats ADD CONSTRAINT fk_teamstats_season FOREIGN KEY (SeasonID) REFERENCES Season(SeasonID);
ALTER TABLE TeamStats ADD CONSTRAINT fk_teamstats_team FOREIGN KEY (TeamID) REFERENCES Team(TeamID);
ALTER TABLE PlayerStats ADD CONSTRAINT fk_playerstats_match FOREIGN KEY (MatchID) REFERENCES Match(MatchID);
ALTER TABLE PlayerStats ADD CONSTRAINT fk_playerstats_player FOREIGN KEY (PlayerID) REFERENCES Player(PlayerID);
ALTER TABLE Sponsorship ADD CONSTRAINT fk_sponsorship_team FOREIGN KEY (TeamID) REFERENCES Team(TeamID);
ALTER TABLE Sponsorship ADD CONSTRAINT fk_sponsorship_season FOREIGN KEY (SeasonID) REFERENCES Season(SeasonID);

-- =============================================
-- DATABASE CREATION COMPLETE
-- Total Tables: 28
-- Innovative Features: 6
-- =============================================
"""

# Write the second part of SQL script to file
with open('ProKabaddi_Database_Part2.sql', 'w') as f:
    f.write(sql_script_part2)

print("✅ Generated Part 2 of SQL Script with:")
print("- Innovative Feature 3: Advanced Touch Detection")
print("- Innovative Feature 4: Fan Engagement Analytics")
print("- Innovative Feature 5: Performance Prediction Engine")
print("- Innovative Feature 6: Nutrition & Recovery Tracking")
print("- Remaining core tables and all foreign key constraints")
print("\nFile saved as: ProKabaddi_Database_Part2.sql")
print("Total tables in Part 2: 17 tables")
print("\n🎯 COMPLETE DATABASE:")
print("- Total Tables: 28")
print("- Innovative Features: 6")
print("- Estimated Records: >10,000")