class NumberCount:
    def solution(*args,**kwargs):
        num_list=list(args)
        val=kwargs.get("value")
        return num_list.count(val)
        
Num_count_instance=NumberCount()
print(Num_count_instance.solution(10,10,20,20,30,40,10,50,value=10))  
  
print("==============")

class Rbi:
    def gold_loan_rate(self):
        print("gold loan rate",8.5)

    def home_loan_rate(self):
        print("home loan rate",9.2)

    def car_loan_rate(self):
        print("car loan",8.5)    

class HDFC(Rbi):
    def gold_loan_rate(self):
        print("gold loan rate",9)

    def home_loan_rate(self):
        print("home loan rate",9.5)

    def car_loan_rate(self):
        print("car loan",10.5)  

HDFC_instance=HDFC()
HDFC_instance.gold_loan_rate()
HDFC_instance.home_loan_rate()
HDFC_instance.car_loan_rate()        
    
