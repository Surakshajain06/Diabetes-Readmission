
# Project Title
This project focuses on predicting whether a diabetic patient will be readmitted to the hospital within 30 days of discharge using patient encounter data from hospitals.

Hospital readmissions are not only a sign of poor recovery or treatment issues but also lead to increased healthcare costs(in america the hospital is penalised for readmission) and resource strain. By identifying high-risk patients early, hospitals can take preventive steps to improve care quality and reduce unnecessary readmissions.  
The main goal is to build a machine learning model that can accurately classify whether a diabetic patient will:Not be readmitted,be readmitted after 30 days,be readmitted within 30 days (which is the key outcome of interest).  
### ML Workflow
* Data Cleaning and Preprocessing
* Exploratory Data Analysis (EDA)
* Feature Encoding and Selection
* Model Training (Decision Trees, Random Forest, etc.)
* Model Evaluation (F1-score, Precision, Recall)
* GUI for easy prediction input



## Let's understand the dataset
This data was collected from 130 US hospitals and integrated delivery networks (IDNs) between 1999 and 2008. The exact names of the hospitals are not disclosed due to privacy and compliance with HIPAA (Health Insurance Portability and Accountability Act) regulations.Originally this dataset was released as a part of research publication in "Predictive modeling of hospital readmissions using metaheuristics and data mining"
Authors: Strack et al., 2014
Published in: Health Care Management Science.

#### Key Notes:

* The data is de-identified — all patient, hospital, and provider information is anonymized.

* It was extracted from the Health Facts® database, a real-world clinical database created and maintained by Cerner Corporation, a major healthcare IT company. This database collects anonymized electronic health records (EHRs) from many hospitals and healthcare facilities that use Cerner’s software systems.

* Hospitals vary in size, location, and services, which adds diversity to the dataset.

#### Columns of the dataset  

1. Identifiers
- encounter_id: Unique ID for a hospital visit.

- patient_nbr: Unique ID for the patient (can appear in multiple rows if the patient had multiple admissions).(nbr - number)

2. Demographics  

* race: Ethnic background (e.g., Caucasian, AfricanAmerican).  
* gender: Male/Female.  
* age: In brackets (e.g., [40-50), [70-80)). (These are taken as strings hence an object data type) 
* weight: Often missing (?), contains weight brackets like [75-100).
3. Hospital Admission Details

* admission_type_id: Reason for admission (e.g., emergency, elective).  
* discharge_disposition_id: Where the patient went after discharge (e.g., home, expired).  
* admission_source_id: Where the patient was admitted from (e.g., physician referral, emergency room).  
* time_in_hospital: Number of days spent in the hospital.

4. Payer and Specialty 
* payer_code: Insurance or payment code (e.g., Medicare, private). 
* medical_specialty: Doctor's specialty (e.g., cardiology, surgery, missing for many).

5. Procedures and Medications
* num_lab_procedures: Number of lab tests during the encounter. 
* num_procedures: Number of procedures (non-lab). 
* num_medications: Total medications given during the stay. 
* number_outpatient, number_emergency, number_inpatient: Number of visits to each facility type in the past year.

6. Diagnoses
* diag_1, diag_2, diag_3: ICD-9 codes  for the 3 main diagnoses. (Diabetic related code - 250.xx and read about ICD codes for different conditions also)
    
    (diag_1- Main diagnosis for which the patient got admitted, diag_2 - secondary diagnosis which is afferectingthe treament of primary diagnosis, diag_3 - This is a third issue, which may or may not be serious, but it's still noted in their record.)
* number_diagnoses: Total number of diagnoses recorded in the visit. 
7. Lab Results
* max_glu_serum: Indicates blood glucose test result: 
   None, Norm, >200, >300

* A1Cresult: Indicates A1C test result (refers to the Hemoglobin A1C (HbA1c) test result, which measures a diabetic patient's average blood glucose level over the past 2 to 3 months.It tells how much glucose is attached to hemoglobin in red blood cells.Higher levels indicate poorer blood sugar control over time):None, Norm, >7, >8

8. Medication Columns  
There are 22 drug-related columns for diabetes management.
Examples: metformin, glipizide, insulin, pioglitazone, etc.

#### Values:
* No: Not prescribed
* Steady: Continued as before
* Up: Increased dose
* Down: Decreased dose

9. Combination Drugs
* Drugs like glyburide-metformin, glipizide-metformin, etc.

#### Target column: 
10.readmitted:
* NO: Not readmitted
* >30: Readmitted after more than 30 days
* <30: Readmitted within 30 days (considered critical in healthcare ML)
<!-- This was good -->