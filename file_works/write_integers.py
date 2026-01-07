file_path="python-works/file_works/integers.text"
fw=open(file_path,"w")
for num in range(100,600):
    fw.write(str(num)+"/n")