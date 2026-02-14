
# Generate Fan Engagement Analytics Data
# Part 9: FanEngagement, SocialMetrics, ViewerAnalytics

import random
from datetime import datetime, timedelta

fan_sql = """-- =============================================
-- PRO KABADDI LEAGUE - DATA INSERTION SCRIPT
-- PART 9: FAN ENGAGEMENT ANALYTICS
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- =============================================
-- FAN ENGAGEMENT DATA (1500 records)
-- =============================================

INSERT INTO FanEngagement (EngagementID, MatchID, TeamID, PlayerID, Timestamp, EngagementType, IntensityLevel, SentimentScore, NoiseLevel, SocialMediaMentions, LocationZone) VALUES\n"""

engagement_types = ['Cheer', 'Boo', 'Applause', 'Chant', 'Social_Post', 'Vote']
intensity_levels = ['Low', 'Medium', 'High', 'Extreme']
zones = [
    'Section-A', 'Section-B', 'Section-C', 'Section-D',
    'VIP-Box', 'Corporate-Seating', 'General-Stand', 'Student-Section'
]

engage_id = 1
# Generate engagement for first 150 matches (10 events per match)
for match_id in range(1, 151):
    for _ in range(10):
        team_id = random.randint(1, 12)
        player_id = random.randint(1, 300) if random.random() < 0.6 else 'NULL'
        
        engagement_type = random.choice(engagement_types)
        intensity = random.choice(intensity_levels)
        
        # Sentiment: -100 to +100
        if engagement_type in ['Cheer', 'Applause', 'Vote']:
            sentiment = round(random.uniform(50, 100), 2)
        elif engagement_type == 'Boo':
            sentiment = round(random.uniform(-100, -30), 2)
        else:
            sentiment = round(random.uniform(-20, 80), 2)
        
        noise_level = round(random.uniform(75, 115), 2)  # decibels
        mentions = random.randint(100, 5000)
        zone = random.choice(zones)
        
        fan_sql += f"({engage_id}, {match_id}, {team_id}, {player_id}, NOW(), '{engagement_type}', '{intensity}', {sentiment}, {noise_level}, {mentions}, '{zone}')"
        
        if engage_id < 1500:
            fan_sql += ",\n"
        else:
            fan_sql += ";\n"
        
        engage_id += 1
        
        if engage_id > 1500:
            break
    
    if engage_id > 1500:
        break

# Social Metrics Data
fan_sql += """
-- =============================================
-- SOCIAL METRICS DATA (750 records)
-- =============================================

INSERT INTO SocialMetrics (MetricID, MatchID, Platform, Timestamp, Mentions, Likes, Shares, Comments, Hashtags, SentimentAnalysis, TrendingScore, InfluencerEngagement) VALUES\n"""

platforms = ['Twitter', 'Instagram', 'Facebook', 'YouTube', 'TikTok']
hashtag_templates = [
    '["#ProKabaddi", "#VivoPKL", "#PKL2024"]',
    '["#Kabaddi", "#IndianSports", "#PKLFinal"]',
    '["#TeamIndia", "#KabaddiLovers", "#SportsPride"]',
    '["#PKLAction", "#LiveKabaddi", "#ThrillingMatch"]',
    '["#DefenseWins", "#RaidMaster", "#SuperTackle"]'
]

metric_id = 1
# 5 social metrics per match (one per platform) for 150 matches
for match_id in range(1, 151):
    for platform in platforms:
        mentions = random.randint(500, 50000)
        likes = random.randint(1000, 100000)
        shares = random.randint(100, 10000)
        comments = random.randint(200, 20000)
        
        hashtags = random.choice(hashtag_templates)
        sentiment = '{"positive": ' + str(random.randint(50, 80)) + ', "negative": ' + str(random.randint(10, 30)) + ', "neutral": ' + str(random.randint(10, 20)) + '}'
        trending = round(random.uniform(30, 95), 2)
        influencer_engage = random.randint(5, 150)
        
        fan_sql += f"({metric_id}, {match_id}, '{platform}', NOW(), {mentions}, {likes}, {shares}, {comments}, '{hashtags}', '{sentiment}', {trending}, {influencer_engage})"
        
        if metric_id < 750:
            fan_sql += ",\n"
        else:
            fan_sql += ";\n"
        
        metric_id += 1
        
        if metric_id > 750:
            break
    
    if metric_id > 750:
        break

# Viewer Analytics Data
fan_sql += """
-- =============================================
-- VIEWER ANALYTICS DATA (600 records)
-- =============================================

INSERT INTO ViewerAnalytics (ViewerID, MatchID, ViewingPlatform, ViewerCount, PeakViewers, AverageViewTime, DropOffPoints, RegionalBreakdown, AgeGroupBreakdown, EngagementMetrics) VALUES\n"""

viewing_platforms = ['TV', 'Mobile', 'Web', 'Stadium', 'VR']

viewer_id = 1
# 4 platform views per match for 150 matches
for match_id in range(1, 151):
    for _ in range(4):
        platform = random.choice(viewing_platforms)
        
        if platform == 'Stadium':
            viewers = random.randint(3000, 12000)
            peak = viewers
            avg_time = random.randint(35, 45)
        elif platform == 'TV':
            viewers = random.randint(50000, 500000)
            peak = int(viewers * random.uniform(1.2, 1.5))
            avg_time = random.randint(30, 42)
        elif platform == 'Mobile':
            viewers = random.randint(20000, 200000)
            peak = int(viewers * random.uniform(1.1, 1.4))
            avg_time = random.randint(20, 35)
        elif platform == 'Web':
            viewers = random.randint(10000, 80000)
            peak = int(viewers * random.uniform(1.15, 1.3))
            avg_time = random.randint(25, 38)
        else:  # VR
            viewers = random.randint(500, 5000)
            peak = int(viewers * random.uniform(1.05, 1.2))
            avg_time = random.randint(15, 30)
        
        dropoff = '{"15min": ' + str(random.randint(10, 20)) + ', "30min": ' + str(random.randint(5, 15)) + '}'
        regional = '{"North": ' + str(random.randint(20, 40)) + ', "South": ' + str(random.randint(15, 35)) + ', "East": ' + str(random.randint(10, 25)) + ', "West": ' + str(random.randint(15, 30)) + '}'
        age_group = '{"18-25": ' + str(random.randint(25, 40)) + ', "26-35": ' + str(random.randint(30, 45)) + ', "36-50": ' + str(random.randint(15, 25)) + ', "50+": ' + str(random.randint(5, 15)) + '}'
        engagement = '{"avg_session": ' + str(avg_time) + ', "interactions": ' + str(random.randint(100, 1000)) + '}'
        
        fan_sql += f"({viewer_id}, {match_id}, '{platform}', {viewers}, {peak}, {avg_time}, '{dropoff}', '{regional}', '{age_group}', '{engagement}')"
        
        if viewer_id < 600:
            fan_sql += ",\n"
        else:
            fan_sql += ";\n"
        
        viewer_id += 1
        
        if viewer_id > 600:
            break
    
    if viewer_id > 600:
        break

fan_sql += """
-- =============================================
-- VERIFICATION
-- =============================================

SELECT 'FanEngagement' AS TableName, COUNT(*) AS RecordCount FROM FanEngagement;
SELECT 'SocialMetrics' AS TableName, COUNT(*) AS RecordCount FROM SocialMetrics;
SELECT 'ViewerAnalytics' AS TableName, COUNT(*) AS RecordCount FROM ViewerAnalytics;

SET FOREIGN_KEY_CHECKS = 1;
"""

with open('PKL_Data_Insert_Part9_Fan_Analytics.sql', 'w', encoding='utf-8') as f:
    f.write(fan_sql)

print("✅ Part 9: Fan Engagement Analytics Data Generated")
print("Records: 1500 FanEngagement + 750 SocialMetrics + 600 ViewerAnalytics = 2850 records")
print("File: PKL_Data_Insert_Part9_Fan_Analytics.sql\n")
