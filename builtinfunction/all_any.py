lst=[12,13,14,15,16]
#even(all)
even=[num%2==0 for num in lst]
is_all_even=all(even)
print(is_all_even)

#endswith ful
lst=["housefull","beautiful","peaceful","harmful","thinkful","powerful"]
ends_ful=[w.endswith("ful") for w in lst]
print(all(ends_ful))

#startswith pro(example of any)
lst=["program","problem","prefect","apple"]
starts_pro=[w.startswith("pro") for w in lst]
print(any(starts_pro))

#prime number
number =15
print(not any([number%i==0 for i in range(2,number)]))

