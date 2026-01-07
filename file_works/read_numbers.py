file_path="python-works/file_works/number.text"
fr=open(file_path,"r")
for line in fr:
    line=line.rstrip("\n")
    print(line[::-1])