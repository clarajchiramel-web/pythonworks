usd_inr_rates=[88.79, 88.77, 88.63, 88.63, 88.41, 88.23, 88.23]
#average rate
total=0
for r in usd_inr_rates:
    total+=r
print(total)  
average=total/len(usd_inr_rates)
print(round(average,2))

print("=====")
#max 
maximum= max(usd_inr_rates)
print(maximum)
print("====")
#min
minmum=min(usd_inr_rates)
print(minmum)
print("=====")

#length
length=len(usd_inr_rates)
print(length)

#highest difference
highest_difference=usd_inr_rates[0]-usd_inr_rates[1]
for i in range(0,len(usd_inr_rates)-1):
    j=i+1
    current_difference=abs(usd_inr_rates[i]-usd_inr_rates[j])
    if current_difference>highest_difference:
        highest_difference=current_difference

print(highest_difference)        









