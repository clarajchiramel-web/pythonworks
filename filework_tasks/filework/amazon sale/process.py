import csv 
file_path="python-works/filework_tasks/filework/amazon sale/amazon_sales_2025_INR_cleaned.csv"
fr=open(file_path,"r")
reader=csv.DictReader(fr)
data=[row for row in reader]
print(len(data))

