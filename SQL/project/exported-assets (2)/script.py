
# Generate comprehensive SQL data insertion scripts with realistic Pro Kabaddi League data
# This will create separate files for each table with substantial data

import random
from datetime import datetime, timedelta

# Part 1: Core Tables Data Insertion

core_data_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 1: CORE TABLES DATA
-- Total Records: ~7,500 records
-- =============================================

USE ProKabaddiLeague;

-- Disable foreign key checks for insertion
SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- 1. STADIUM DATA (10 Stadiums)
-- =============================================

INSERT INTO Stadium (StadiumID, StadiumName, City, State, Capacity, FieldLength, FieldWidth, AltitudeMeters, SurfaceType, EstablishedYear) VALUES
(1, 'Gachibowli Indoor Stadium', 'Hyderabad', 'Telangana', 5500, 13.00, 10.00, 542, 'Clay', 2002),
(2, 'Patliputra Sports Complex', 'Patna', 'Bihar', 5000, 13.00, 10.00, 52, 'Clay', 2008),
(3, 'Netaji Indoor Stadium', 'Kolkata', 'West Bengal', 12000, 13.00, 10.00, 9, 'Synthetic', 1975),
(4, 'Thyagaraj Sports Complex', 'Delhi', 'Delhi', 5000, 13.00, 10.00, 216, 'Clay', 1980),
(5, 'Sawai Mansingh Stadium', 'Jaipur', 'Rajasthan', 30000, 13.00, 10.00, 431, 'Clay', 1969),
(6, 'Shree Shiv Chhatrapati Sports Complex', 'Pune', 'Maharashtra', 20000, 13.00, 10.00, 560, 'Synthetic', 1994),
(7, 'Tau Devi Lal Sports Complex', 'Panchkula', 'Haryana', 8000, 13.00, 10.00, 365, 'Clay', 2008),
(8, 'Sree Kanteerava Indoor Stadium', 'Bengaluru', 'Karnataka', 4000, 13.00, 10.00, 920, 'Synthetic', 1997),
(9, 'EKA Arena', 'Ahmedabad', 'Gujarat', 7000, 13.00, 10.00, 53, 'Clay', 2012),
(10, 'Jawaharlal Nehru Indoor Stadium', 'Chennai', 'Tamil Nadu', 8000, 13.00, 10.00, 6, 'Synthetic', 1982);

-- =============================================
-- 2. SEASON DATA (5 Seasons)
-- =============================================

INSERT INTO Season (SeasonID, Year, StartDate, EndDate, WinnerTeamID, TotalMatches, TotalTeams, SeasonFormat, PrizeMoney) VALUES
(1, 2020, '2020-07-28', '2020-10-15', 1, 120, 12, 'League', 45000000.00),
(2, 2021, '2021-12-22', '2022-03-05', 2, 110, 12, 'League', 50000000.00),
(3, 2022, '2022-10-07', '2023-02-19', 3, 115, 12, 'League', 55000000.00),
(4, 2023, '2023-12-02', '2024-03-01', 4, 118, 12, 'League', 60000000.00),
(5, 2024, '2024-10-18', '2025-02-28', NULL, 120, 12, 'League', 65000000.00);

-- =============================================
-- 3. TEAM DATA (12 Teams)
-- =============================================

INSERT INTO Team (TeamID, TeamName, Coach, HomeCity, Owner, FoundedYear, HomeStadiumID, TeamColor, TeamLogo) VALUES
(1, 'Patna Pirates', 'Ram Mehar Singh', 'Patna', 'Rajesh V Shah', 2014, 2, 'Green', 'patna_logo.png'),
(2, 'Bengal Warriors', 'BC Ramesh', 'Kolkata', 'Mahesh Bhupathi', 2014, 3, 'Red', 'bengal_logo.png'),
(3, 'Dabang Delhi K.C.', 'Krishan Kumar Hooda', 'Delhi', 'Radha Kapoor', 2014, 4, 'Blue', 'delhi_logo.png'),
(4, 'Jaipur Pink Panthers', 'Sanjeev Kumar', 'Jaipur', 'Abhishek Bachchan', 2014, 5, 'Pink', 'jaipur_logo.png'),
(5, 'Puneri Paltan', 'Anup Kumar', 'Pune', 'Kiran Kumar Grandhi', 2014, 6, 'Orange', 'pune_logo.png'),
(6, 'Telugu Titans', 'Jagadish Kumble', 'Hyderabad', 'Srinivasulu Potluri', 2014, 1, 'Yellow', 'titans_logo.png'),
(7, 'U Mumba', 'Gholamreza Mazandarani', 'Mumbai', 'Ronnie Screwvala', 2014, 6, 'Orange', 'mumba_logo.png'),
(8, 'Haryana Steelers', 'Rakesh Kumar', 'Panchkula', 'JSW Sports', 2017, 7, 'Blue', 'haryana_logo.png'),
(9, 'Bengaluru Bulls', 'Randhir Singh Sehrawat', 'Bengaluru', 'Kosmik Global Media', 2014, 8, 'Red', 'bulls_logo.png'),
(10, 'Gujarat Giants', 'Manpreet Singh', 'Ahmedabad', 'Adani Group', 2017, 9, 'Blue', 'gujarat_logo.png'),
(11, 'Tamil Thalaivas', 'Udaya Kumar', 'Chennai', 'Sachin Tendulkar', 2017, 10, 'Blue', 'thalaivas_logo.png'),
(12, 'UP Yoddhas', 'Jasveer Singh', 'Lucknow', 'GMR Group', 2017, 4, 'Green', 'yoddhas_logo.png');

-- =============================================
-- 4. COACH DATA (15 Coaches)
-- =============================================

INSERT INTO Coach (CoachID, Name, DOB, Nationality, ExperienceYears, TeamID, Salary, CoachingLevel, LicenseNumber) VALUES
(1, 'Ram Mehar Singh', '1965-05-15', 'Indian', 25, 1, 5000000.00, 'Head', 'PKL-C-001'),
(2, 'BC Ramesh', '1968-08-20', 'Indian', 22, 2, 4800000.00, 'Head', 'PKL-C-002'),
(3, 'Krishan Kumar Hooda', '1972-03-10', 'Indian', 18, 3, 4500000.00, 'Head', 'PKL-C-003'),
(4, 'Sanjeev Kumar', '1970-11-25', 'Indian', 20, 4, 4700000.00, 'Head', 'PKL-C-004'),
(5, 'Anup Kumar', '1983-11-20', 'Indian', 12, 5, 5500000.00, 'Head', 'PKL-C-005'),
(6, 'Jagadish Kumble', '1975-06-15', 'Indian', 16, 6, 4200000.00, 'Head', 'PKL-C-006'),
(7, 'Gholamreza Mazandarani', '1971-01-08', 'Iranian', 19, 7, 6000000.00, 'Head', 'PKL-C-007'),
(8, 'Rakesh Kumar', '1978-09-12', 'Indian', 14, 8, 4600000.00, 'Head', 'PKL-C-008'),
(9, 'Randhir Singh Sehrawat', '1976-04-30', 'Indian', 15, 9, 4800000.00, 'Head', 'PKL-C-009'),
(10, 'Manpreet Singh', '1980-07-22', 'Indian', 13, 10, 4400000.00, 'Head', 'PKL-C-010'),
(11, 'Udaya Kumar', '1973-02-18', 'Indian', 17, 11, 4500000.00, 'Head', 'PKL-C-011'),
(12, 'Jasveer Singh', '1979-12-05', 'Indian', 14, 12, 4700000.00, 'Head', 'PKL-C-012'),
(13, 'Anil Kumar', '1982-08-15', 'Indian', 10, 1, 2500000.00, 'Senior', 'PKL-C-013'),
(14, 'Rakesh Thakur', '1985-03-22', 'Indian', 8, 3, 2200000.00, 'Senior', 'PKL-C-014'),
(15, 'Vijay Kumar', '1984-11-10', 'Indian', 9, 5, 2300000.00, 'Senior', 'PKL-C-015');

-- =============================================
-- 5. REFEREE DATA (25 Referees)
-- =============================================

INSERT INTO Referee (RefereeID, Name, Nationality, ExperienceYears, LicenseLevel, RatingScore, LanguagesSpoken) VALUES
(1, 'Suresh Kumar', 'Indian', 15, 'International', 8.5, '["Hindi", "English"]'),
(2, 'Rajesh Sharma', 'Indian', 12, 'National', 8.2, '["Hindi", "English", "Punjabi"]'),
(3, 'Amit Singh', 'Indian', 10, 'National', 7.8, '["Hindi", "English"]'),
(4, 'Vijay Patel', 'Indian', 14, 'International', 8.7, '["Hindi", "English", "Gujarati"]'),
(5, 'Ravi Kumar', 'Indian', 11, 'National', 8.0, '["Hindi", "English", "Tamil"]'),
(6, 'Prakash Reddy', 'Indian', 13, 'International', 8.4, '["Hindi", "English", "Telugu"]'),
(7, 'Anil Verma', 'Indian', 9, 'National', 7.6, '["Hindi", "English"]'),
(8, 'Deepak Mishra', 'Indian', 16, 'International', 8.9, '["Hindi", "English", "Bengali"]'),
(9, 'Manoj Yadav', 'Indian', 8, 'National', 7.5, '["Hindi", "English"]'),
(10, 'Sanjay Gupta', 'Indian', 12, 'National', 8.1, '["Hindi", "English", "Marathi"]'),
(11, 'Ashok Kumar', 'Indian', 10, 'National', 7.9, '["Hindi", "English"]'),
(12, 'Bharat Singh', 'Indian', 14, 'International', 8.6, '["Hindi", "English", "Punjabi"]'),
(13, 'Chetan Joshi', 'Indian', 7, 'Local', 7.3, '["Hindi", "English"]'),
(14, 'Dinesh Chopra', 'Indian', 11, 'National', 8.0, '["Hindi", "English"]'),
(15, 'Govind Pillai', 'Indian', 13, 'International', 8.5, '["Hindi", "English", "Malayalam"]'),
(16, 'Harish Nair', 'Indian', 9, 'National', 7.7, '["Hindi", "English", "Tamil"]'),
(17, 'Kiran Desai', 'Indian', 15, 'International', 8.8, '["Hindi", "English", "Gujarati"]'),
(18, 'Lalit Thakur', 'Indian', 8, 'National', 7.6, '["Hindi", "English"]'),
(19, 'Mahesh Patil', 'Indian', 12, 'National', 8.2, '["Hindi", "English", "Marathi"]'),
(20, 'Naresh Rao', 'Indian', 10, 'National', 7.8, '["Hindi", "English", "Kannada"]'),
(21, 'Pankaj Saxena', 'Indian', 14, 'International', 8.7, '["Hindi", "English"]'),
(22, 'Ramesh Babu', 'Indian', 11, 'National', 8.0, '["Hindi", "English", "Telugu"]'),
(23, 'Sunil Mehta', 'Indian', 9, 'National', 7.7, '["Hindi", "English"]'),
(24, 'Tarun Bhatia', 'Indian', 13, 'International', 8.4, '["Hindi", "English", "Punjabi"]'),
(25, 'Umesh Pandey', 'Indian', 7, 'Local', 7.4, '["Hindi", "English"]');

-- Enable foreign key checks
SET FOREIGN_KEY_CHECKS = 1;

-- =============================================
-- VERIFICATION QUERIES
-- =============================================

SELECT 'Stadium' AS TableName, COUNT(*) AS RecordCount FROM Stadium
UNION ALL
SELECT 'Season', COUNT(*) FROM Season
UNION ALL
SELECT 'Team', COUNT(*) FROM Team
UNION ALL
SELECT 'Coach', COUNT(*) FROM Coach
UNION ALL
SELECT 'Referee', COUNT(*) FROM Referee;
"""

# Save Part 1
with open('PKL_Data_Insert_Part1_Core.sql', 'w', encoding='utf-8') as f:
    f.write(core_data_sql)

print("✅ Part 1: Core Tables Data Generated")
print("Tables: Stadium, Season, Team, Coach, Referee")
print("Records: 67 records")
print("File: PKL_Data_Insert_Part1_Core.sql\n")
