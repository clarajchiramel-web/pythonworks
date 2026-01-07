gold_rates_1gm_22k=[11185,11185,11185,11235,11135,11225,11290]

  

total=0
for g in gold_rates_1gm_22k:
    total+=g
print(total)  

average=total/len(gold_rates_1gm_22k)
print(round(average,2))

maximum= max(gold_rates_1gm_22k)
print(maximum)


minmum=min(gold_rates_1gm_22k)
print(minmum)

length=len(gold_rates_1gm_22k)
print(length)

