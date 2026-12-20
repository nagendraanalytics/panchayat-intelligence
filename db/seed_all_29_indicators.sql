-- Clear old rows for LGD-999999 (optional: keep only if you want clean reseed)
DELETE FROM indicator_value WHERE gp_code = 'LGD-999999';

-- Subject 2
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,2,'2.1','Wasteland treatment',0.40,'S02-I01','% wasteland treated / brought under cultivation','%',42,60,70,'R','Revenue/agri register','Degraded patches remain','42 ha treated',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,2,'2.2','Soil conservation works',0.35,'S02-I02','Hectares treated as % of area','%',2.5,4,65,'F','Field inspection','Erosion in slopes','Contour bunding',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,2,'2.3','Land records support',0.25,'S02-I03','% parcels with updated records','%',88,95,80,'R','Revenue','Some legacy disputes','Digitisation camp',NULL,NULL);

-- Subject 3
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,3,'3.1','Structure functionality',0.30,'S03-I01','% water harvesting structures functional','%',90,95,85,'F','Field geo-photo','2 structures silted','Desilting drive','PMKSY-WDC',0.80),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,3,'3.2','Irrigation potential utilised',0.30,'S03-I02','% potential utilised','%',82,90,80,'P','Irrigation dept','Tail-end gaps','Channel repair','PMKSY',0.75),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,3,'3.3','Watershed treatment',0.20,'S03-I03','% planned area achieved','%',78,85,80,'P','WDC-PMKSY','Slope treatment lag','Check dams',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,3,'3.4','Water budgeting',0.20,'S03-I04','Water budget prepared & implemented (0-100)','index',70,100,70,'R','GPDP','Not monitored quarterly','VWSC review','Atal Bhujal',0.65);

-- Subject 4
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,4,'4.1','Vaccination coverage',0.30,'S04-I01','% livestock vaccinated annually','%',92,95,90,'P','Bharat Pashudhan','Some stray cattle missed','Mega vaccination camp','NADP',0.90),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,4,'4.2','Breed improvement',0.25,'S04-I02','AI coverage of breedable cattle','%',65,80,70,'P','Bharat Pashudhan','Low awareness of AI','AI sub-centre camp',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,4,'4.3','Veterinary services',0.25,'S04-I03','LAC / first-aid functional (0-100)','index',80,100,80,'F','Inspection','Vet visits twice a week','LAC stocked','RGM',0.70),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,4,'4.4','Fodder & production',0.20,'S04-I04','Fodder availability','days/yr',240,300,70,'R','GP register','Summer shortage','Fodder bank','NLM',0.60);

-- Subject 5
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,5,'5.1','Water body development',0.35,'S05-I01','% ponds stocked / developed','%',60,80,70,'F','Field inspection','3 ponds unstocked','Stocked 3 new ponds','PMMSY',0.80),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,5,'5.2','Production',0.30,'S05-I02','Fish production trend (index)','index',75,100,75,'P','Fisheries dept','Low seed quality','Training on seed selection',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,5,'5.3','Cooperatives',0.35,'S05-I03','Cooperative / SHG active (0-100)','index',60,100,60,'R','GP register','No cooperative formed','SHG formed','NRLM',0.55);

-- Subject 6
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,6,'6.1','Plantation & survival',0.45,'S06-I01','Saplings planted & survival %','index',74,100,74,'F','Geo-photo','Some roadside failure','1,800 saplings','NAP',0.75),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,6,'6.2','Nursery',0.25,'S06-I02','Nursery functional (0-100)','index',70,100,70,'F','Inspection','Seasonal supply','Village nursery','MGNREGA',0.65),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,6,'6.3','Protection committee',0.30,'S06-I03','Village forest committee active (0-100)','index',65,100,65,'R','Minutes','Meets irregularly','Committee reformed',NULL,NULL);

-- Subject 7
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,7,'7.1','MSP coverage',0.45,'S07-I01','% MFP gatherers covered under MSP','%',60,85,68,'P','TRIFED/tribal dept','Middlemen still active','MSP procurement camp','MSP-MFP',0.85),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,7,'7.2','Haat infrastructure',0.30,'S07-I02','Haat infra score (0-100)','index',55,100,55,'F','Field','No storage shade','Haat platform','TRIFED',0.60),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,7,'7.3','Van Dhan',0.25,'S07-I03','Van Dhan Kendra/SHG operational','count',2,6,40,'P','TRIFED','Only 2 Kendras','2 new Van Dhan SHGs','Van Dhan',0.70);

-- Subject 8
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,8,'8.1','Enterprise density',0.30,'S08-I01','Micro-enterprises per 1,000 HH','ratio',6,15,60,'P','DIC','Low credit awareness','9 PMFME units','PMFME',0.75),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,8,'8.2','Scheme linkage',0.25,'S08-I02','PMFME/PMEGP beneficiaries','count',7,10,70,'P','PMFME portal','DPR support needed','DRP handholding',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,8,'8.3','Common facility',0.25,'S08-I03','Common processing unit (0-100)','index',60,100,60,'F','Field','No cold storage','Unit established','PMKSY-SAMPADA',0.65),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,8,'8.4','Credit & skills',0.20,'S08-I04','% entrepreneurs with credit+training','%',45,60,68,'P','DIC','Collateral barrier','22 trained',NULL,NULL);

-- Subject 9
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,9,'9.1','Artisan identification',0.40,'S09-I01','Artisans identified & supported','count',31,50,65,'R','GP register','Young artisans leaving','31 artisans onboarded','KVIC',0.70),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,9,'9.2','Credit linkage',0.30,'S09-I02','% artisans with credit linkage','%',50,80,60,'P','DIC/KVIC','No collateral','PMEGP linkage',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,9,'9.3','Production & sales',0.30,'S09-I03','% units with active production','%',74,85,75,'H','Sample','Weak packaging','Design workshop',NULL,NULL);

-- Subject 10
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,10,'10.1','PMAY-G progress',0.30,'S10-I01','% sanctioned PMAY-G houses completed','%',98,95,100,'P','AwaasSoft','3 pending geo-tag','Completion drive','PMAY-G',0.98),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,10,'10.2','Pucca house coverage',0.30,'S10-I02','% eligible HH with pucca house','%',92,90,100,'P','SECC/Awaas+','Few kutcha left','40 houses built',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,10,'10.3','Convergence',0.25,'S10-I03','% completed houses with toilet+power+water','%',99,95,100,'P','Convergence MIS','—','100% convergence','SBM-G/JJM',0.95),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,10,'10.4','Housing quality',0.15,'S10-I04','% houses with safe structure+ventilation','%',90,90,90,'F','Inspection','—','Mason training',NULL,NULL);

-- Subject 11
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,11,'11.1','Source inventory',0.20,'S11-I02','% sources Class A/B','%',96,85,100,'F','Field','1 unprotected well','Well protected','JJM',0.90),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,11,'11.2','Household coverage',0.30,'S11-I04','% HH with functional tap connection (FHTC)','%',97,95,100,'P','JJM IMIS','12 migrant HH pending','120 new FHTCs','JJM',1.00),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,11,'11.2','Household coverage',0.30,'S11-I07','Average supply duration','hrs/day',8,8,100,'R','Scheme records','—','24x7 trial in 2 wards',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,11,'11.3','Water quality',0.20,'S11-I09','% samples meeting IS 10500 norms','%',100,95,100,'P','JJM quality module','—','Monthly FTK tests','JJM',0.95),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,11,'11.4','Scheme functionality',0.15,'S11-I13','% piped schemes Class A/B','%',97,90,100,'F','Field','Pump house valve','New pump house','JJM',0.90),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,11,'11.5','O&M & tariff',0.15,'S11-I18','% HH paying water tariff','%',75,80,80,'R','GP accounts','Tariff awareness','Tariff notified',NULL,NULL);

-- Subject 12
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,12,'12.1','Fodder banks',0.35,'S12-I01','Fodder banks/units established','count',4,6,70,'R','GP register','Summer gap','4 fodder banks','NLM',0.70),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,12,'12.2','Plantation',0.30,'S12-I02','Hectares under fodder/fuel plantation','ha',68,100,68,'R','GP register','Small parcels','68 ha planted','MGNREGA',0.65),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,12,'12.3','Clean fuel access',0.35,'S12-I03','% HH with clean cooking fuel','%',92,95,92,'H','Sample','Wood burning in 60 HH','Ujjwala camp','PMUY',0.90);

-- Subject 13
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,13,'13.1','Habitation connectivity',0.35,'S13-I01','% habitations with all-weather road','%',97,95,100,'P','PMGSY/Mission Antyodaya','—','2 km blacktopped','PMGSY',0.90),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,13,'13.2','Road condition',0.30,'S13-I02','% GP road length in good condition','%',90,90,90,'F','Inspection','Monsoon potholes','Patch work','MGNREGA',0.80),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,13,'13.3','Culverts/bridges',0.20,'S13-I03','% culverts/bridges functional','%',95,95,95,'F','Field','1 culvert damaged','Repaired culvert',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,13,'13.4','Maintenance regime',0.15,'S13-I05','O&M plan & funds in place (0-100)','index',80,100,80,'R','GP accounts','—','O&M ring-fenced',NULL,NULL);

-- Subject 14
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,14,'14.1','Household electrification',0.40,'S14-I01','% households electrified','%',99,98,100,'P','DISCOM','—','100 new connections','DDUGJY',0.95),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,14,'14.2','Street lighting',0.30,'S14-I02','% street lights functional','%',96,95,100,'F','Field','20 lights faulty','LED retrofit','RDSS',0.85),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,14,'14.3','Supply quality',0.30,'S14-I03','Average supply hours/day','hrs/day',18,18,100,'P','DISCOM','—','Feeder upgrade',NULL,NULL);

-- Subject 15
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,15,'15.1','Rooftop solar',0.40,'S15-I01','Rooftop solar installations','count',18,40,55,'P','PM Surya Ghar','High upfront cost','180 panels facilitated','PM Surya Ghar',0.70),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,15,'15.2','Solar street lights/biogas',0.35,'S15-I02','Solar street lights/biogas functional','count',40,80,50,'F','Field','Battery failures','60 solar lights','MNRE',0.65),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,15,'15.3','GP assets on RE',0.25,'S15-I03','GP assets on renewable energy (0-100)','index',60,100,60,'F','Field','Only panchayat office','GP office solar',NULL,NULL);

-- Subject 16
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,16,'16.1','Employment access',0.35,'S16-I01','% HH with >=1 member in gainful employment','%',88,90,90,'P','VB-G RAM G/NRLM','Seasonal migration','280 person-days','MGNREGA',0.95),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,16,'16.2','SHG mobilisation',0.35,'S16-I02','SHGs + % bank-linked/federated','count',74,90,85,'P','NRLM MIS','Credit linkage delay','74 SHGs active','DAY-NRLM',0.90),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,16,'16.3','Works through GP',0.30,'S16-I03','% VB-G RAM G works executed by GP','%',62,65,90,'P','VB-G RAM G MIS','—','62% works via GP',NULL,NULL);

-- Subject 17
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,17,'17.1','Enrolment and access',0.20,'S17-I01','% children 6-14 attending >=80%','%',70,90,60,'P','UDISE+','12 out-of-school','Retention drive',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,17,'17.2','Retention and transition',0.25,'S17-I05','Grade 1->5 retention rate','%',82,95,64,'P','UDISE+','Dropout after grade 5','Bridge course','Samagra Shiksha',0.55),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,17,'17.3','School infrastructure',0.20,'S17-I10','% schools Class A/B','%',80,90,80,'F','Field','No separate girls toilet','2 rooms added',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,17,'17.4','Teachers',0.20,'S17-I17','Teacher attendance rate','%',78,95,56,'R','SMC register','2 vacancies','SMC monitoring',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,17,'17.5','Learning outcomes',0.15,'S17-I21','% Grade 3 foundational literacy','%',55,85,53,'P','PARAKH/NAS','Low FLN levels','Remedial classes',NULL,NULL);

-- Subject 18
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,18,'18.1','Training coverage',0.40,'S18-I01','Youth trained annually','count',48,50,70,'P','PMKVY/DDU-GKY','Low awareness','48 trained','PMKVY',0.75),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,18,'18.2','Placement',0.35,'S18-I02','% trained placed/self-employed','%',46,70,55,'P','Placement tracker','No local jobs','Placement camp',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,18,'18.3','PM Vishwakarma',0.25,'S18-I03','Stage-I verifications done (0-100)','index',65,100,65,'P','PM Vishwakarma','Verification backlog','31 verified','PM Vishwakarma',0.80);

-- Subject 19
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,19,'19.1','Centres functional',0.50,'S19-I01','Adult learning centre functional (0-100)','index',50,100,50,'R','GP register','Irregular hours','Evening centre',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,19,'19.2','Learners',0.50,'S19-I02','Learners enrolled/completed','count',26,50,50,'R','Centre records','Low retention','Motivation camps',NULL,NULL);

-- Subject 20
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,20,'20.1','Facility',0.50,'S20-I01','Library/reading room status (0-100)','index',56,100,56,'F','Field','No dedicated staff','Community librarian',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,20,'20.2','Book stock',0.50,'S20-I02','Book stock','count',210,500,42,'R','Register','Old/outdated books','New books added',NULL,NULL);

-- Subject 21
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,21,'21.1','Events supported',0.55,'S21-I01','Events/fairs supported in year','count',6,8,72,'R','GP register','Low youth participation','Cultural fest',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,21,'21.2','Heritage protection',0.45,'S21-I02','Heritage assets maintained (0-100)','index',65,100,65,'F','Field','Temple wall damaged','Restoration',NULL,NULL);

-- Subject 22
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,22,'22.1','Market infrastructure',0.40,'S22-I01','Haat infrastructure score (0-100)','index',60,100,60,'F','Field','No waste bins','Sheds built','MGNREGA',0.70),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,22,'22.2','Fee collection',0.35,'S22-I02','Fee collection & accounts','count',2,3,70,'R','GP accounts','Leaks in collection','Auction of fees',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,22,'22.3','Oversight',0.25,'S22-I03','Committee/Gram Sabha review (0-100)','index',55,100,55,'R','Minutes','Not quarterly','Market committee',NULL,NULL);

-- Subject 23
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,23,'23.1','Sanitation coverage',0.25,'S23-I01','% HH with functional toilet','%',90,95,90,'P','SBM-G MIS','7 toilets damaged','150 verified','SBM-G',0.90),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,23,'23.2','ODF/SLWM',0.20,'S23-I02','ODF status (index)','index',75,100,75,'P','SBM-G','SLWM not complete','Soak pits',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,23,'23.3','Immunisation',0.25,'S23-I03','% children fully immunised','%',91,95,91,'P','HMIS','3 dropouts','ASHA drive','NHM',0.85),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,23,'23.4','Facility functionality',0.15,'S23-I05','SC/PHC functionality (index)','index',75,100,75,'F','Inspection','Drug stockouts','Telemedicine',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,23,'23.5','VHSNC',0.15,'S23-I06','VHSNC meetings held (of 12)','count',10,12,83,'R','VHSNC minutes','—','10 meetings held',NULL,NULL);

-- Subject 24
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,24,'24.1','AWC enrolment',0.35,'S24-I01','% children 0-6 enrolled in AWC','%',86,95,85,'P','Poshan Tracker','Migrant children','AWC upgrade',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,24,'24.2','Nutrition outcomes',0.40,'S24-I02','SAM/MAM decline over 2 yrs (index)','index',80,100,80,'P','Poshan Tracker','Seasonal anaemia','Poshan Vatika',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,24,'24.3','VHNDs',0.25,'S24-I03','VHNDs held (of 12)','count',10,12,83,'R','VHSNC minutes','—','Monthly VHNDs',NULL,NULL);

-- Subject 25
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,25,'25.1','SHG coverage of women',0.40,'S25-I01','% women in SHGs','%',74,85,76,'P','NRLM MIS','Upper-caste women low','SHG outreach','DAY-NRLM',0.80),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,25,'25.2','Women participation',0.30,'S25-I02','Mahila Sabha held (0-100)','index',70,100,70,'R','Minutes','—','Mahila Sabha monthly',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,25,'25.3','Grievance platform',0.30,'S25-I03','Nari Adalat/grievance platform (0-100)','index',65,100,65,'R','GP register','Not popular','Nari Adalat started','Mission Shakti',0.70);

-- Subject 26
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,26,'26.1','Pension coverage',0.45,'S26-I01','% eligible receiving pension','%',94,95,94,'P','NSAP/state portal','2 pending KYC','Pension camp',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,26,'26.2','UDID coverage',0.35,'S26-I02','% PwD with UDID','%',82,85,82,'P','UDID portal','Low awareness','UDID camp','DEPwD',0.80),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,26,'26.3','Verification',0.20,'S26-I03','Verification + Gram Sabha (0-100)','index',75,100,75,'R','Minutes','Not quarterly','GS verified list',NULL,NULL);

-- Subject 27
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,27,'27.1','Habitation infrastructure',0.40,'S27-I01','% SC/ST habitations with basic services','%',88,95,88,'P','Mission Antyodaya','1 hamlet lacks drainage','Hamlet drainage','SCP/TSP',0.80),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,27,'27.2','Scheme coverage',0.35,'S27-I02','% SC/ST HH covered by >=1 scheme','%',90,95,90,'P','Sample','Some eligible excluded','Scheme camp',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,27,'27.3','Hostel/support',0.25,'S27-I03','Hostels/scholarships functional (0-100)','index',70,100,70,'P','Dept','Hostel seats limited','New rooms',NULL,NULL);

-- Subject 28
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,28,'28.1','Card coverage',0.35,'S28-I01','% ration cards Aadhaar-seeded & active','%',98,98,100,'P','PDS portal','—','100% seeding','NFSA',0.95),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,28,'28.2','FPS transactions',0.35,'S28-I02','% FPS transactions via ePoS','%',99,98,100,'P','PDS portal','—','ePoS live','ONORC',0.95),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,28,'28.3','Oversight',0.30,'S28-I04','FPS committee inspections + social audit','count',6,4,100,'R','Minutes','—','6 inspections',NULL,NULL);

-- Subject 29
INSERT INTO indicator_value (tenant_id,gp_code,cycle_year,subject_no,sub_component_id,sub_component_name,sub_component_weight,indicator_id,indicator_name,unit,raw_value,target_value,normalised_score,source_type,evidence_ref,problem_summary,improvement_summary,scheme_code,attribution_tier) VALUES
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,29,'29.1','Asset functionality',0.45,'S29-I01','% community assets functional','%',78,95,70,'F','Asset register + field','22% non-functional','Repaired 15 assets',NULL,NULL),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,29,'29.2','O&M budget',0.35,'S29-I02','O&M allocation + spend as % of need','%',45,75,60,'R','GP accounts','Under-spent','O&M fund ring-fenced','XV FC',0.75),
('11111111-1111-1111-1111-111111111111','LGD-999999',2025,29,'29.3','Asset register',0.20,'S29-I03','Asset register maintained (0-100)','index',64,100,64,'R','eGramSwaraj','Not geo-tagged','Geo-tagging started',NULL,NULL)
ON CONFLICT (gp_code, cycle_year, indicator_id) DO NOTHING;
