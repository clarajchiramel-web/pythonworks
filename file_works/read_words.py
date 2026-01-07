file_path="python-works/file_works/words.text"
fr=open(file_path,"r")
st=set()
for line in fr:
    line=line.rstrip("\n")
    st.add(line)
print(st)    