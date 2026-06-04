#from ehrql import show
#from ehrql.tables.core import patients, practice_registrations, clinical_events, medications
#Index date 
#index_date = "2022-01-30"
#show(patients)
#adult =  patients.age_on(index_date)>=17  # adults patients 
#is_alive =patients.is_alive_on(index_date)
#male= patients.sex=="male"
#show(patients.age_on(index_date),patients.sex ,male,adult,is_alive,adult & is_alive) 
#show(patients.sex=="male")   #

#NEW CODES (ADDITIONAL)
from ehrql import case, when, show, Dataset
from ehrql.tables.core import patients,practice_registrations, clinical_events, medications
# Dataset
dataset = Dataset()
# Index date

index_date = "2022-01-30"  

# Population

#Practice informations

#practice_registrations has multiple rows per patient (a patient can have several registrations over time)

#We willl choose the earliest registration
first_registration = practice_registrations.sort_by(
    practice_registrations.start_date
).first_for_patient()
dataset.practice = first_registration.practice_pseudo_id
#dataset.start_date = first_registration.start_date
#dataset.end_date = first_registration.end_date
#Patients
adult = patients.age_on(index_date) >= 17
alive = patients.is_alive_on(index_date)
dataset.define_population(adult & alive)
# Variables:This will allow me to visualize columns names 

dataset.age = patients.age_on(index_date)
#----------------------------------------
# Age groups
# ---------------------------------------
#Single age group
age = patients.age_on(index_date)
dataset.age_1 = case(
    when(age < 18).then(1),
    when(age <= 30).then(2),
    when(age <= 40).then(3),
    when(age <= 50).then(4),
    when(age <= 60).then(5),
    when(age <= 70).then(6),
    when(age <= 80).then(7),
    when(age <= 100).then(8)
)
#Age_2
dataset.age_2 = case(
    when(age < 18).then("0-17"),
    when(age < 30).then("18-29"),
    when(age < 40).then("30-39"),
    when(age < 50).then("40-49"),
    when(age < 60).then("50-59"),
    when(age < 70).then("60-69"),
    when(age < 80).then("70-79"),
    when(age <= 100).then("80-100"),
)
#Age group # for UTI. This can be done in actions for analysis (yamal document)
dataset.age_15_64 = (                   # For UTIs
    (patients.age_on(index_date) >= 15)
    & (patients.age_on(index_date) <= 64)
)
#Additional variables 
dataset.sex = patients.sex
#dataset.male = patients.sex == "male"
#dataset.female = patients.sex=="female"
# Medications
dataset.has_medication = medications.exists_for_patient()
# Most recent medication date for medication
dataset.medication_date = medications.sort_by(medications.date).last_for_patient().date

PFstart = "2024-01-30" 

dataset.pf_period = case(
    when(medications.sort_by(medications.date).last_for_patient().date >= PFstart).then(1),
    otherwise=0
)
dataset.medication_count = medications.count_for_patient() #Medication count
#show(medications)
show(dataset)
#show(patients)
#show(practice_registrations)
#show(clinical_events)
#show(medications)
