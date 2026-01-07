import csv
file_path="python-works/filework_tasks/filework/heart disease/Heart_Disease_Prediction.csv"
fr=open(file_path,"r")
reader=csv.DictReader(fr)
data=[row for row in reader]
#print raw data
print(len(data))
#print age
ages = [row.get("Age") for row in data]
print(ages)
#Extract all cholesterol values
cholesterol = [row.get("Cholesterol") for row in data]
print(cholesterol)
#Extract all heart disease results
heart_disease = [row.get("Heart Disease") for row in data]
print(heart_disease)
#Extract all maximum heart rates
max_hr = [row.get("Max HR") for row in data]
print(max_hr)
#Extract ages of patients with Heart Disease Presence
presence_age = [row.get("Age") for row in data if row.get("Heart Disease") == "Presence"]
print(presence_age)
#Extract cholesterol values greater than 300
high_chol = [row.get("Cholesterol") for row in data if int(row.get("Cholesterol")) > 300]
print(high_chol)
#Extract ages of female patients
female_age = [row.get("Age") for row in data if row.get("Sex") == "0"]
print(female_age)
#Extract BP of patients without heart disease
bp_absence = [row.get("BP") for row in data if row.get("Heart Disease") == "Absence"]
print(bp_absence)

