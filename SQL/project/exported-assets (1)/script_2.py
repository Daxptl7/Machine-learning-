# Generate comprehensive SQL CREATE statements for the enhanced database
sql_script = """
-- =============================================
-- PRO KABADDI LEAGUE DATABASE CREATION SCRIPT
-- Enhanced with 6 Innovative Features
-- Team: You and Vaibhav
-- =============================================

CREATE DATABASE ProKabaddiLeague;
USE ProKabaddiLeague;

-- =============================================
-- CORE EXISTING TABLES (ENHANCED)
-- =============================================

-- Stadium Table
CREATE TABLE Stadium (
    StadiumID INT PRIMARY KEY AUTO_INCREMENT,
    StadiumName VARCHAR(100) NOT NULL,
    City VARCHAR(50) NOT NULL,
    State VARCHAR(50) NOT NULL,
    Capacity INT NOT NULL,
    FieldLength DECIMAL(5,2) DEFAULT 13.00,
    FieldWidth DECIMAL(5,2) DEFAULT 10.00,
    AltitudeMeters INT DEFAULT 0,
    SurfaceType ENUM('Clay', 'Synthetic', 'Grass') DEFAULT 'Clay',
    EstablishedYear YEAR,
    INDEX idx_city (City),
    INDEX idx_capacity (Capacity)
);

-- Season Table
CREATE TABLE Season (
    SeasonID INT PRIMARY KEY AUTO_INCREMENT,
    Year YEAR NOT NULL,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,
    WinnerTeamID INT,
    TotalMatches INT DEFAULT 0,
    TotalTeams INT DEFAULT 12,
    SeasonFormat ENUM('League', 'Tournament', 'Mixed') DEFAULT 'League',
    PrizeMoney DECIMAL(15,2),
    INDEX idx_year (Year)
);

-- Team Table  
CREATE TABLE Team (
    TeamID INT PRIMARY KEY AUTO_INCREMENT,
    TeamName VARCHAR(100) NOT NULL UNIQUE,
    Coach VARCHAR(100),
    HomeCity VARCHAR(50) NOT NULL,
    Owner VARCHAR(100),
    FoundedYear YEAR,
    HomeStadiumID INT,
    Captain_PlayerID INT,
    TeamColor VARCHAR(20),
    TeamLogo VARCHAR(255),
    INDEX idx_homecity (HomeCity),
    INDEX idx_teamname (TeamName)
);

-- Coach Table (Enhanced)
CREATE TABLE Coach (
    CoachID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100) NOT NULL,
    DOB DATE,
    Nationality VARCHAR(50),
    ExperienceYears INT DEFAULT 0,
    TeamID INT,
    Salary DECIMAL(12,2),
    CoachingLevel ENUM('Junior', 'Senior', 'Head') DEFAULT 'Head',
    LicenseNumber VARCHAR(50),
    INDEX idx_team (TeamID)
);

-- Player Table (Enhanced)
CREATE TABLE Player (
    PlayerID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100) NOT NULL,
    DOB DATE NOT NULL,
    Nationality VARCHAR(50) NOT NULL,
    ROLE ENUM('Raider', 'Defender', 'All-Rounder') NOT NULL,
    TeamID INT NOT NULL,
    Height DECIMAL(5,2),
    Weight DECIMAL(5,2),
    PlayingPosition VARCHAR(50),
    JerseyNumber INT,
    Experience INT DEFAULT 0,
    Salary DECIMAL(12,2),
    MarketValue DECIMAL(12,2),
    SocialMediaFollowers INT DEFAULT 0,
    INDEX idx_team (TeamID),
    INDEX idx_role (ROLE),
    UNIQUE KEY unique_jersey_team (TeamID, JerseyNumber)
);

-- Match Table (Enhanced)
CREATE TABLE Match (
    MatchID INT PRIMARY KEY AUTO_INCREMENT,
    SeasonID INT NOT NULL,
    StadiumID INT NOT NULL,
    MatchDate DATETIME NOT NULL,
    Team1ID INT NOT NULL,
    Team2ID INT NOT NULL,
    WinnerTeamID INT,
    ScoreTeam1 INT DEFAULT 0,
    ScoreTeam2 INT DEFAULT 0,
    RefereeID INT,
    MatchType ENUM('League', 'Qualifier', 'Eliminator', 'Final') DEFAULT 'League',
    Temperature DECIMAL(4,1),
    Humidity DECIMAL(5,2),
    Attendance INT,
    MatchDuration INT, -- in minutes
    INDEX idx_season (SeasonID),
    INDEX idx_date (MatchDate),
    INDEX idx_teams (Team1ID, Team2ID)
);

-- =============================================
-- INNOVATIVE FEATURE 1: REAL-TIME BIOMETRIC MONITORING
-- =============================================

-- BiometricData Table
CREATE TABLE BiometricData (
    BiometricID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    MatchID INT NOT NULL,
    Timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    HeartRate INT,
    BloodPressure VARCHAR(10), -- format: "120/80"
    OxygenSaturation DECIMAL(5,2),
    CoreTemperature DECIMAL(4,2),
    StressLevel ENUM('Low', 'Medium', 'High', 'Critical') DEFAULT 'Low',
    FatigueIndex DECIMAL(5,2), -- 0-100 scale
    HydrationLevel DECIMAL(5,2),
    INDEX idx_player_match (PlayerID, MatchID),
    INDEX idx_timestamp (Timestamp)
);

-- PlayerHealth Table
CREATE TABLE PlayerHealth (
    HealthID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    Date DATE NOT NULL,
    OverallFitnessScore DECIMAL(5,2), -- 0-100 scale
    InjuryStatus ENUM('Healthy', 'Minor Injury', 'Major Injury', 'Recovering') DEFAULT 'Healthy',
    MedicalClearance BOOLEAN DEFAULT TRUE,
    LastCheckupDate DATE,
    DoctorNotes TEXT,
    BMI DECIMAL(5,2),
    BodyFatPercentage DECIMAL(5,2),
    INDEX idx_player (PlayerID),
    INDEX idx_date (Date)
);

-- =============================================
-- INNOVATIVE FEATURE 2: INJURY PREDICTION SYSTEM  
-- =============================================

-- InjuryHistory Table
CREATE TABLE InjuryHistory (
    InjuryID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    InjuryDate DATE NOT NULL,
    InjuryType VARCHAR(100) NOT NULL,
    BodyPart ENUM('Head', 'Neck', 'Shoulder', 'Arm', 'Wrist', 'Back', 'Chest', 'Knee', 'Ankle', 'Foot', 'Other') NOT NULL,
    Severity ENUM('Minor', 'Moderate', 'Major', 'Severe') NOT NULL,
    RecoveryTime INT, -- days
    Treatment TEXT,
    CausedByPlayerID INT, -- if injury caused by another player
    PreventionScore DECIMAL(5,2), -- how preventable was it (0-100)
    ReturnToPlayDate DATE,
    INDEX idx_player (PlayerID),
    INDEX idx_date (InjuryDate),
    INDEX idx_bodypart (BodyPart)
);

-- RiskAssessment Table
CREATE TABLE RiskAssessment (
    AssessmentID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    Date DATE NOT NULL,
    InjuryRiskScore DECIMAL(5,2), -- 0-100 scale
    RiskFactors JSON, -- store multiple risk factors
    RecommendedActions TEXT,
    AssessmentAlgorithm VARCHAR(50) DEFAULT 'ML-v1.0',
    AccuracyScore DECIMAL(5,2),
    ModelVersion VARCHAR(20),
    INDEX idx_player (PlayerID),
    INDEX idx_date (Date),
    INDEX idx_risk_score (InjuryRiskScore)
);

-- MovementAnalysis Table
CREATE TABLE MovementAnalysis (
    AnalysisID INT PRIMARY KEY AUTO_INCREMENT,
    PlayerID INT NOT NULL,
    MatchID INT NOT NULL,
    Timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    MovementType ENUM('Sprint', 'Tackle', 'Raid', 'Jump', 'Dodge', 'Other') NOT NULL,
    Velocity DECIMAL(6,2), -- km/h
    Acceleration DECIMAL(6,2),
    ImpactForce DECIMAL(8,2), -- Newtons
    MovementEfficiency DECIMAL(5,2), -- 0-100 scale
    RiskIndicator BOOLEAN DEFAULT FALSE,
    INDEX idx_player_match (PlayerID, MatchID),
    INDEX idx_movement_type (MovementType)
);

-- Save this as part 1, will continue with remaining tables
"""

# Write the first part of SQL script to file
with open('ProKabaddi_Database_Part1.sql', 'w') as f:
    f.write(sql_script)

print("✅ Generated Part 1 of SQL Script with:")
print("- Core existing tables (enhanced)")
print("- Innovative Feature 1: Real-time Biometric Monitoring")
print("- Innovative Feature 2: Injury Prediction System")
print("\nFile saved as: ProKabaddi_Database_Part1.sql")
print("Total tables in Part 1: 11 tables")