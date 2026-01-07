import csv
file_path="python-works/filework_tasks/filework/mental_health/mental_health_social_media_dataset.csv"
fr=open(file_path,"r")
reader=csv.DictReader(fr)
data=[row for row in reader]
print(len(data))

#exract person_name
person_name=[n.get("person_name") for n in data]
print(person_name)

#print age
age=[a.get("age") for a in data ]
print(age)

#print gender
gender=[g.get("gender") for g in data]
print(gender)

#count of stressed
stressed=[d for d in data if d.get("mental_state")=="Stressed"]
print("stressed",len(stressed))

# avg sleep hours
sleep_hours = [float(s.get("sleep_hours")) for s in data]
avg = sum(sleep_hours) / len(sleep_hours)
print("Average_sleep_hours:", avg)

#avg daily screentime
screentime=[float(s.get("daily_screen_time_min")) for s in data]
avg=sum(screentime)/len(screentime)
print("Average screen time:",avg)

#mood level<6
low_mood=[l.get("person_name") for l in data if int(l.get("mood_level"))<6]
print(len(low_mood))

#mood level >6
mood_level=[l.get("person_name") for l in data if int(l.get("mood_level"))>6]
print(len(mood_level))

#count healthy
healthy = [p for p in data if p.get("mental_state") == "Healthy"]
print(len(healthy))