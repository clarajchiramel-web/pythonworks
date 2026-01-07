import csv
class AiDataSet:
    data:list
    def __init__(self):
        file_path="python-works/object oriented programming/ai_impact jobs/AI_Impact_on_Jobs_2030.csv"
        fr=open(file_path,"r")
        reader=csv.DictReader(fr)
        self.data=[row for row in reader]

    def display(self):
        print(len(self.data))
    def display_first_record(self):
        print(self.data[0])    

Spotify_instance1=AiDataSet()
Spotify_instance1.display()
Spotify_instance1.display_first_record()    

