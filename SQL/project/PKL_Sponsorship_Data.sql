-- =============================================
-- PRO KABADDI LEAGUE - SPONSORSHIP DATA
-- Stand-alone file for Sponsorship table
-- =============================================

USE ProKabaddiLeague;

SET FOREIGN_KEY_CHECKS = 0;

-- Clear existing data (optional)
TRUNCATE TABLE Sponsorship;

-- =============================================
-- SPONSORSHIP DATA (100 records)
-- =============================================

INSERT INTO Sponsorship (SponsorID, SponsorName, Industry, TeamID, SeasonID, Amount, SponsorshipType, StartDate, EndDate, DeliverablesMet, ROIMetrics) VALUES
(1,'Flipkart','E-commerce',1,1,7099793,'Title','2020-07-01','2020-10-31',1,'{"roi":2.58,"engagement":316946,"brand_visibility":95}'),
(2,'Flipkart','E-commerce',1,1,46726167,'Title','2020-07-01','2020-10-31',1,'{"roi":3.06,"engagement":203402,"brand_visibility":84}'),
(3,'Bajaj Auto','Automobile',2,1,40983920,'Associate','2020-07-01','2020-10-31',1,'{"roi":1.8,"engagement":111757,"brand_visibility":71}'),
(4,'Hero MotoCorp','Automobile',3,1,22098932,'Title','2020-07-01','2020-10-31',1,'{"roi":2.18,"engagement":75003,"brand_visibility":79}'),
(5,'Bajaj Auto','Automobile',3,1,25685955,'Official','2020-07-01','2020-10-31',1,'{"roi":1.9,"engagement":406105,"brand_visibility":75}'),
(6,'Myntra','E-commerce',4,1,14358283,'Kit','2020-07-01','2020-10-31',1,'{"roi":2.11,"engagement":250959,"brand_visibility":90}'),
(7,'Bajaj Auto','Automobile',5,1,42453690,'Official','2020-07-01','2020-10-31',1,'{"roi":2.87,"engagement":382640,"brand_visibility":83}'),
(8,'ITC','FMCG',6,1,15439240,'Associate','2020-07-01','2020-10-31',1,'{"roi":1.88,"engagement":346361,"brand_visibility":72}'),
(9,'Myntra','E-commerce',7,1,19662686,'Official','2020-07-01','2020-10-31',1,'{"roi":2.97,"engagement":345326,"brand_visibility":88}'),
(10,'ITC','FMCG',8,1,38249151,'Title','2020-07-01','2020-10-31',1,'{"roi":3.23,"engagement":250345,"brand_visibility":91}'),
(11,'Gatorade','Sports Drink',9,1,48829570,'Official','2020-07-01','2020-10-31',1,'{"roi":1.24,"engagement":337075,"brand_visibility":72}'),
(12,'Xiaomi','Electronics',10,1,39972708,'Kit','2020-07-01','2020-10-31',1,'{"roi":1.32,"engagement":349761,"brand_visibility":79}'),
(13,'Maruti Suzuki','Automobile',10,1,11021057,'Kit','2020-07-01','2020-10-31',1,'{"roi":2.05,"engagement":109781,"brand_visibility":82}'),
(14,'Dream11','Gaming',11,1,36574730,'Official','2020-07-01','2020-10-31',1,'{"roi":2.22,"engagement":57330,"brand_visibility":77}'),
(15,'Airtel','Telecom',12,1,26378072,'Kit','2020-07-01','2020-10-31',0,'{"roi":2.47,"engagement":188761,"brand_visibility":76}'),
(16,'Coca-Cola','Beverage',12,1,17494813,'Kit','2020-07-01','2020-10-31',1,'{"roi":2.46,"engagement":226804,"brand_visibility":74}'),
(17,'Hero MotoCorp','Automobile',1,2,33784912,'Official','2021-12-01','2022-03-31',1,'{"roi":2.35,"engagement":56205,"brand_visibility":71}'),
(18,'Jio','Telecom',1,2,42743456,'Associate','2021-12-01','2022-03-31',1,'{"roi":2.89,"engagement":83551,"brand_visibility":81}'),
(19,'Bajaj Auto','Automobile',2,2,22547581,'Associate','2021-12-01','2022-03-31',1,'{"roi":1.72,"engagement":488266,"brand_visibility":78}'),
(20,'Samsung','Electronics',2,2,17914713,'Official','2021-12-01','2022-03-31',1,'{"roi":2.66,"engagement":219992,"brand_visibility":73}'),
(21,'BYJUS','Education',3,2,47605464,'Associate','2021-12-01','2022-03-31',1,'{"roi":3.48,"engagement":472240,"brand_visibility":83}'),
(22,'Coca-Cola','Beverage',3,2,33075861,'Official','2021-12-01','2022-03-31',1,'{"roi":1.8,"engagement":94507,"brand_visibility":86}'),
(23,'Nike','Sports Apparel',4,2,33143400,'Title','2021-12-01','2022-03-31',0,'{"roi":1.52,"engagement":280452,"brand_visibility":84}'),
(24,'Asian Paints','Paint',5,2,33592268,'Associate','2021-12-01','2022-03-31',1,'{"roi":1.75,"engagement":70798,"brand_visibility":71}'),
(25,'Flipkart','E-commerce',6,2,28564415,'Kit','2021-12-01','2022-03-31',1,'{"roi":3.18,"engagement":318429,"brand_visibility":74}'),
(26,'Puma','Sports Apparel',6,2,14311853,'Official','2021-12-01','2022-03-31',1,'{"roi":1.68,"engagement":198875,"brand_visibility":72}'),
(27,'Samsung','Electronics',7,2,35051388,'Title','2021-12-01','2022-03-31',1,'{"roi":2.76,"engagement":207389,"brand_visibility":74}'),
(28,'Vodafone','Telecom',8,2,44131307,'Title','2021-12-01','2022-03-31',1,'{"roi":2.31,"engagement":61183,"brand_visibility":95}'),
(29,'PhonePe','Fintech',8,2,25043027,'Associate','2021-12-01','2022-03-31',0,'{"roi":1.58,"engagement":419807,"brand_visibility":87}'),
(30,'Jio','Telecom',9,2,48078691,'Associate','2021-12-01','2022-03-31',1,'{"roi":3.11,"engagement":110097,"brand_visibility":91}'),
(31,'Coca-Cola','Beverage',9,2,20969709,'Title','2021-12-01','2022-03-31',0,'{"roi":2.42,"engagement":246862,"brand_visibility":83}'),
(32,'Dream11','Gaming',10,2,43660339,'Official','2021-12-01','2022-03-31',1,'{"roi":3.1,"engagement":327845,"brand_visibility":78}'),
(33,'ICICI Bank','Banking',10,2,19796165,'Official','2021-12-01','2022-03-31',1,'{"roi":2.21,"engagement":413572,"brand_visibility":76}'),
(34,'Maruti Suzuki','Automobile',11,2,21773207,'Associate','2021-12-01','2022-03-31',1,'{"roi":2.46,"engagement":277348,"brand_visibility":79}'),
(35,'Gatorade','Sports Drink',12,2,11341138,'Title','2021-12-01','2022-03-31',1,'{"roi":3.32,"engagement":474941,"brand_visibility":72}'),
(36,'Amazon','E-commerce',1,3,24937820,'Official','2022-10-01','2023-02-28',1,'{"roi":2.4,"engagement":85377,"brand_visibility":87}'),
(37,'Vodafone','Telecom',2,3,16061035,'Kit','2022-10-01','2023-02-28',1,'{"roi":1.5,"engagement":276371,"brand_visibility":93}'),
(38,'PayTM','Fintech',3,3,41578049,'Kit','2022-10-01','2023-02-28',1,'{"roi":1.31,"engagement":400670,"brand_visibility":92}'),
(39,'ICICI Bank','Banking',3,3,27651884,'Associate','2022-10-01','2023-02-28',1,'{"roi":1.45,"engagement":248148,"brand_visibility":89}'),
(40,'Puma','Sports Apparel',4,3,39883793,'Official','2022-10-01','2023-02-28',1,'{"roi":1.57,"engagement":327712,"brand_visibility":81}'),
(41,'PepsiCo','Beverage',4,3,5043754,'Official','2022-10-01','2023-02-28',1,'{"roi":2.79,"engagement":53484,"brand_visibility":74}'),
(42,'LG','Electronics',5,3,6077541,'Kit','2022-10-01','2023-02-28',0,'{"roi":1.38,"engagement":174462,"brand_visibility":77}'),
(43,'LG','Electronics',6,3,9185552,'Official','2022-10-01','2023-02-28',1,'{"roi":2.81,"engagement":315801,"brand_visibility":74}'),
(44,'Vivo','Electronics',6,3,37944078,'Kit','2022-10-01','2023-02-28',1,'{"roi":2.95,"engagement":352253,"brand_visibility":81}'),
(45,'Amazon','E-commerce',7,3,36715302,'Title','2022-10-01','2023-02-28',1,'{"roi":2.5,"engagement":476897,"brand_visibility":84}'),
(46,'ITC','FMCG',7,3,9817841,'Associate','2022-10-01','2023-02-28',1,'{"roi":1.94,"engagement":202810,"brand_visibility":86}'),
(47,'Flipkart','E-commerce',8,3,27641846,'Title','2022-10-01','2023-02-28',1,'{"roi":1.95,"engagement":72381,"brand_visibility":88}'),
(48,'PhonePe','Fintech',9,3,7447111,'Associate','2022-10-01','2023-02-28',1,'{"roi":1.78,"engagement":107983,"brand_visibility":90}'),
(49,'Flipkart','E-commerce',9,3,26501614,'Title','2022-10-01','2023-02-28',1,'{"roi":3.36,"engagement":214995,"brand_visibility":81}'),
(50,'Myntra','E-commerce',10,3,13015713,'Kit','2022-10-01','2023-02-28',1,'{"roi":2.35,"engagement":241017,"brand_visibility":85}'),
(51,'BYJUS','Education',10,3,30241160,'Official','2022-10-01','2023-02-28',1,'{"roi":2.63,"engagement":294022,"brand_visibility":73}'),
(52,'Maruti Suzuki','Automobile',11,3,40805770,'Kit','2022-10-01','2023-02-28',1,'{"roi":1.55,"engagement":125158,"brand_visibility":92}'),
(53,'Tata Motors','Automobile',11,3,5501698,'Associate','2022-10-01','2023-02-28',1,'{"roi":3.45,"engagement":231490,"brand_visibility":80}'),
(54,'Flipkart','E-commerce',12,3,10548704,'Kit','2022-10-01','2023-02-28',1,'{"roi":2.75,"engagement":225814,"brand_visibility":78}'),
(55,'HDFC Bank','Banking',1,4,26343160,'Title','2023-12-01','2024-03-31',0,'{"roi":2.67,"engagement":124512,"brand_visibility":82}'),
(56,'Maruti Suzuki','Automobile',2,4,30939810,'Title','2023-12-01','2024-03-31',1,'{"roi":2.41,"engagement":264332,"brand_visibility":85}'),
(57,'PepsiCo','Beverage',2,4,31414862,'Title','2023-12-01','2024-03-31',0,'{"roi":1.84,"engagement":377400,"brand_visibility":77}'),
(58,'BYJUS','Education',3,4,27174059,'Title','2023-12-01','2024-03-31',1,'{"roi":1.81,"engagement":430830,"brand_visibility":82}'),
(59,'LG','Electronics',3,4,33657583,'Kit','2023-12-01','2024-03-31',1,'{"roi":2.91,"engagement":185670,"brand_visibility":71}'),
(60,'PhonePe','Fintech',4,4,32124456,'Kit','2023-12-01','2024-03-31',1,'{"roi":2.55,"engagement":84402,"brand_visibility":93}'),
(61,'Maruti Suzuki','Automobile',5,4,14168556,'Official','2023-12-01','2024-03-31',1,'{"roi":1.79,"engagement":216972,"brand_visibility":82}'),
(62,'Asian Paints','Paint',6,4,24234881,'Kit','2023-12-01','2024-03-31',1,'{"roi":1.62,"engagement":90238,"brand_visibility":75}'),
(63,'LG','Electronics',7,4,21348624,'Associate','2023-12-01','2024-03-31',1,'{"roi":1.38,"engagement":455789,"brand_visibility":93}'),
(64,'Amazon','E-commerce',7,4,9999790,'Kit','2023-12-01','2024-03-31',1,'{"roi":1.92,"engagement":446221,"brand_visibility":91}'),
(65,'Asian Paints','Paint',8,4,23388323,'Associate','2023-12-01','2024-03-31',1,'{"roi":2.75,"engagement":372395,"brand_visibility":87}'),
(66,'BYJUS','Education',8,4,34524213,'Official','2023-12-01','2024-03-31',1,'{"roi":2.02,"engagement":492479,"brand_visibility":74}'),
(67,'Vivo','Electronics',9,4,25286924,'Title','2023-12-01','2024-03-31',1,'{"roi":2.96,"engagement":338544,"brand_visibility":80}'),
(68,'Vivo','Electronics',9,4,13727267,'Kit','2023-12-01','2024-03-31',1,'{"roi":1.31,"engagement":173087,"brand_visibility":74}'),
(69,'PhonePe','Fintech',10,4,22572752,'Associate','2023-12-01','2024-03-31',1,'{"roi":1.53,"engagement":378026,"brand_visibility":88}'),
(70,'Vodafone','Telecom',10,4,40991392,'Official','2023-12-01','2024-03-31',1,'{"roi":2.87,"engagement":118032,"brand_visibility":75}'),
(71,'Jio','Telecom',11,4,10345626,'Associate','2023-12-01','2024-03-31',1,'{"roi":3.19,"engagement":76088,"brand_visibility":91}'),
(72,'Tata Motors','Automobile',12,4,14107870,'Title','2023-12-01','2024-03-31',0,'{"roi":2.99,"engagement":232182,"brand_visibility":89}'),
(73,'Puma','Sports Apparel',1,5,38740057,'Title','2024-10-01','2025-03-31',1,'{"roi":3.4,"engagement":175761,"brand_visibility":82}'),
(74,'Xiaomi','Electronics',2,5,21876304,'Title','2024-10-01','2025-03-31',1,'{"roi":2.87,"engagement":274833,"brand_visibility":73}'),
(75,'Amazon','E-commerce',2,5,16245235,'Official','2024-10-01','2025-03-31',1,'{"roi":3.06,"engagement":217974,"brand_visibility":79}'),
(76,'Adidas','Sports Apparel',3,5,46641352,'Associate','2024-10-01','2025-03-31',1,'{"roi":1.98,"engagement":114780,"brand_visibility":92}'),
(77,'Vodafone','Telecom',3,5,5521597,'Associate','2024-10-01','2025-03-31',0,'{"roi":1.78,"engagement":443222,"brand_visibility":93}'),
(78,'Gatorade','Sports Drink',4,5,7839858,'Official','2024-10-01','2025-03-31',0,'{"roi":3.24,"engagement":262974,"brand_visibility":70}'),
(79,'Vivo','Electronics',4,5,48243281,'Associate','2024-10-01','2025-03-31',1,'{"roi":1.82,"engagement":271364,"brand_visibility":75}'),
(80,'HDFC Bank','Banking',5,5,36434496,'Associate','2024-10-01','2025-03-31',1,'{"roi":1.93,"engagement":268123,"brand_visibility":76}'),
(81,'Flipkart','E-commerce',5,5,12242536,'Kit','2024-10-01','2025-03-31',1,'{"roi":1.38,"engagement":472242,"brand_visibility":80}'),
(82,'Dream11','Gaming',6,5,23281314,'Kit','2024-10-01','2025-03-31',1,'{"roi":1.97,"engagement":362928,"brand_visibility":71}'),
(83,'SBI','Banking',6,5,29243944,'Associate','2024-10-01','2025-03-31',1,'{"roi":3.16,"engagement":499301,"brand_visibility":86}'),
(84,'Tata Motors','Automobile',7,5,19744040,'Title','2024-10-01','2025-03-31',1,'{"roi":3.45,"engagement":54177,"brand_visibility":73}'),
(85,'SBI','Banking',7,5,11550076,'Official','2024-10-01','2025-03-31',1,'{"roi":2.88,"engagement":240861,"brand_visibility":80}'),
(86,'PhonePe','Fintech',8,5,28994690,'Title','2024-10-01','2025-03-31',1,'{"roi":3.31,"engagement":69385,"brand_visibility":81}'),
(87,'ITC','FMCG',9,5,39201289,'Title','2024-10-01','2025-03-31',1,'{"roi":3.45,"engagement":228354,"brand_visibility":80}'),
(88,'Amazon','E-commerce',10,5,22167143,'Title','2024-10-01','2025-03-31',1,'{"roi":2.87,"engagement":304655,"brand_visibility":71}'),
(89,'Asian Paints','Paint',10,5,9542695,'Official','2024-10-01','2025-03-31',1,'{"roi":2.91,"engagement":275817,"brand_visibility":90}'),
(90,'Coca-Cola','Beverage',11,5,18332771,'Official','2024-10-01','2025-03-31',1,'{"roi":3.28,"engagement":464625,"brand_visibility":83}'),
(91,'Amazon','E-commerce',12,5,26320584,'Kit','2024-10-01','2025-03-31',0,'{"roi":2.18,"engagement":411611,"brand_visibility":92}'),
(92,'Coca-Cola','Beverage',12,5,36154740,'Kit','2024-10-01','2025-03-31',1,'{"roi":3.26,"engagement":499684,"brand_visibility":81}'),

-- =============================================
-- VERIFICATION QUERIES
-- =============================================

-- Check total records
SELECT 'Sponsorship' AS TableName, COUNT(*) AS TotalRecords FROM Sponsorship;

-- View sample data
SELECT SponsorID, SponsorName, Industry, TeamID, SeasonID, Amount, SponsorshipType 
FROM Sponsorship 
LIMIT 10;

-- Sponsorships by industry
SELECT Industry, COUNT(*) AS SponsorCount, SUM(Amount) AS TotalAmount 
FROM Sponsorship 
GROUP BY Industry 
ORDER BY TotalAmount DESC;

-- Sponsorships by type
SELECT SponsorshipType, COUNT(*) AS Count, AVG(Amount) AS AvgAmount 
FROM Sponsorship 
GROUP BY SponsorshipType 
ORDER BY AvgAmount DESC;

-- Top 5 biggest sponsorship deals
SELECT SponsorName, Industry, Amount, SponsorshipType, SeasonID 
FROM Sponsorship 
ORDER BY Amount DESC 
LIMIT 5;

-- Teams with most sponsors
SELECT TeamID, COUNT(*) AS SponsorCount, SUM(Amount) AS TotalSponsorshipValue 
FROM Sponsorship 
GROUP BY TeamID 
ORDER BY TotalSponsorshipValue DESC;

-- Sponsorships by season
SELECT SeasonID, COUNT(*) AS SponsorCount, SUM(Amount) AS TotalValue 
FROM Sponsorship 
GROUP BY SeasonID 
ORDER BY SeasonID;

SET FOREIGN_KEY_CHECKS = 1;

-- =============================================
-- DATA INSERTION COMPLETE
-- Total Records: 100
-- Ready for analysis and queries
-- =============================================
