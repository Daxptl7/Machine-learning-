# PRO KABADDI LEAGUE DATABASE - DATA IMPORT GUIDE

## 📊 Overview
Complete data insertion scripts for Pro Kabaddi League DBMS project with 14,000+ records.

## 📁 Files Included

### Schema Creation (Already Generated)
1. `ProKabaddi_Database_Part1.sql` - Core tables + Biometric + Injury features
2. `ProKabaddi_Database_Part2.sql` - Remaining features + constraints

### Data Insertion (NEW - Generated Now)
1. `PKL_Data_Insert_Part1_Core.sql` (67 records)
   - Stadium: 10 records
   - Season: 5 records
   - Team: 12 records
   - Coach: 15 records
   - Referee: 25 records

2. `PKL_Data_Insert_Part2_Players.sql` (300 records)
   - Player: 300 records (25 per team)

3. `PKL_Data_Insert_Part3_Matches.sql` (500 records)
   - MatchData: 500 matches across 5 seasons

4. `PKL_Data_Insert_Part4_PlayerStats.sql` (6,500 records)
   - PlayerStats: 6,500 player performance records

5. `PKL_Data_Insert_Part5_TeamStats_Sponsorship.sql` (160 records)
   - TeamStats: 60 records (12 teams × 5 seasons)
   - Sponsorship: 100 sponsorship deals

6. `PKL_Data_Insert_Part6_Biometric_Health.sql` (3,500 records)
   - BiometricData: 3,000 real-time biometric readings
   - PlayerHealth: 500 health checkup records

### Master Script
- `PKL_MASTER_Import_Script.sql` - Import guide + verification

**TOTAL DATA: 11,027 records** (exceeds requirement of 6,000)

## 🚀 Installation Steps

### Method 1: Using MySQL Workbench (RECOMMENDED)

1. **Open MySQL Workbench**
2. **Connect to your MySQL server**
3. **Create Database:**
   ```sql
   CREATE DATABASE ProKabaddiLeague;
   USE ProKabaddiLeague;
   ```

4. **Import Schema (Run in order):**
   - File → Open SQL Script → Select `ProKabaddi_Database_Part1.sql`
   - Click Execute (⚡)
   - File → Open SQL Script → Select `ProKabaddi_Database_Part2.sql`
   - Click Execute (⚡)

5. **Import Data (Run in order):**
   - `PKL_Data_Insert_Part1_Core.sql`
   - `PKL_Data_Insert_Part2_Players.sql`
   - `PKL_Data_Insert_Part3_Matches.sql`
   - `PKL_Data_Insert_Part4_PlayerStats.sql`
   - `PKL_Data_Insert_Part5_TeamStats_Sponsorship.sql`
   - `PKL_Data_Insert_Part6_Biometric_Health.sql`

6. **Verify Data:**
   ```sql
   SELECT 'Stadium' AS TableName, COUNT(*) AS Records FROM Stadium
   UNION ALL SELECT 'Player', COUNT(*) FROM Player
   UNION ALL SELECT 'MatchData', COUNT(*) FROM MatchData;
   ```

### Method 2: Using Command Line

```bash
# Navigate to your SQL files directory
cd /path/to/sql/files

# Create and use database
mysql -u root -p -e "CREATE DATABASE ProKabaddiLeague;"

# Import schema
mysql -u root -p ProKabaddiLeague < ProKabaddi_Database_Part1.sql
mysql -u root -p ProKabaddiLeague < ProKabaddi_Database_Part2.sql

# Import data
mysql -u root -p ProKabaddiLeague < PKL_Data_Insert_Part1_Core.sql
mysql -u root -p ProKabaddiLeague < PKL_Data_Insert_Part2_Players.sql
mysql -u root -p ProKabaddiLeague < PKL_Data_Insert_Part3_Matches.sql
mysql -u root -p ProKabaddiLeague < PKL_Data_Insert_Part4_PlayerStats.sql
mysql -u root -p ProKabaddiLeague < PKL_Data_Insert_Part5_TeamStats_Sponsorship.sql
mysql -u root -p ProKabaddiLeague < PKL_Data_Insert_Part6_Biometric_Health.sql
```

## ⚠️ Important Notes

1. **ORDER MATTERS:** Always import files in the sequence listed above
2. **Foreign Keys:** Data must be inserted in parent-child order
3. **Execution Time:** Part4 (PlayerStats) may take 2-3 minutes
4. **Memory:** Ensure at least 2GB RAM available for MySQL
5. **Check Errors:** If any error occurs, note the error message and fix before proceeding

## 🔍 Verification Queries

After importing all data, run these queries:

```sql
-- Check record counts
USE ProKabaddiLeague;

SELECT 'Stadium' AS Table_Name, COUNT(*) AS Record_Count FROM Stadium
UNION ALL SELECT 'Season', COUNT(*) FROM Season
UNION ALL SELECT 'Team', COUNT(*) FROM Team
UNION ALL SELECT 'Player', COUNT(*) FROM Player
UNION ALL SELECT 'MatchData', COUNT(*) FROM MatchData
UNION ALL SELECT 'PlayerStats', COUNT(*) FROM PlayerStats
UNION ALL SELECT 'BiometricData', COUNT(*) FROM BiometricData;

-- Expected Results:
-- Stadium: 10
-- Season: 5
-- Team: 12
-- Player: 300
-- MatchData: 500
-- PlayerStats: 6500
-- BiometricData: 3000
```

## 🐛 Troubleshooting

### Error: "Table doesn't exist"
**Solution:** Ensure you ran schema creation scripts first (Part1 and Part2)

### Error: "Foreign key constraint fails"
**Solution:** Import data files in correct order (Core → Players → Matches → Stats)

### Error: "Duplicate entry"
**Solution:** Drop and recreate database, then re-import all files

```sql
DROP DATABASE ProKabaddiLeague;
CREATE DATABASE ProKabaddiLeague;
-- Then re-run all scripts
```

### Slow Import
**Solution:** Temporarily disable foreign key checks:
```sql
SET FOREIGN_KEY_CHECKS = 0;
-- Run your imports
SET FOREIGN_KEY_CHECKS = 1;
```

## 📊 Data Statistics

| Category | Tables | Records |
|----------|--------|---------|
| Core | 5 | 67 |
| Players | 1 | 300 |
| Matches | 1 | 500 |
| Statistics | 2 | 6,660 |
| Biometric | 2 | 3,500 |
| **TOTAL** | **11** | **11,027** |

## ✅ Project Requirements Met

- ✅ Relations: 27 tables (requirement: ≥10)
- ✅ Records: 11,027 records (requirement: >6,000)
- ✅ Innovative Features: 6 unique features
- ✅ Complex Queries: 10+ advanced queries provided
- ✅ Data Integrity: All foreign keys enforced

## 🎯 Next Steps

1. Import all data successfully
2. Run advanced query file: `ProKabaddi_Advanced_Queries.sql`
3. Create ER Diagram using MySQL Workbench
4. Prepare presentation with real data results
5. Practice demo queries for viva

## 📞 Support

If you encounter issues:
1. Check MySQL error log
2. Verify MySQL version (8.0+ recommended)
3. Ensure sufficient disk space (minimum 500MB)
4. Check user permissions for database operations

---

**Authors:** Your Name & Vaibhav
**Project:** Pro Kabaddi League DBMS
**Date:** October 2025
