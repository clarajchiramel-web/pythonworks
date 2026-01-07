file_path = "python-works/file_works/year.text"

fw=open(file_path, "w") 
for year in range(2020, 2025):
    fw.write(str(year) + "/n")