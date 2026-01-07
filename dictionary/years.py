years=[2004,2001,2003,2003,2002,2004,2007,2001,2004,2004,2003,2001]

year_count={}

for y in years:
    if y in year_count:
        year_count[y]+=1 #update
    else:
        year_count[y]=1 #add

print(year_count)            
