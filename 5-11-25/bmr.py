def daily_calorie(gender,weight,height,age,activity_level=1.2):

    if gender =="male":
        bmr=10*weight+6.25*height-5*age+5

    else:
        bmr=10*weight+6.25*height-5*age-161

        return bmr*activity_level
    
print(daily_calorie("female",72,158,22))    
   