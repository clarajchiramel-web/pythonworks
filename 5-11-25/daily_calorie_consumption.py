def daily_calorie_consumption(gender,weight,height,age,activity_level=1.2,goal="loss",target=2,duration=2):
    if gender =="male":
        bmr=10*weight+6.25*height-5*age+5

    else:
        bmr=10*weight+6.25*height-5*age-161

    tdee= bmr*activity_level
    if goal == "loss":
        
        calories_per_day = tdee - (target * 7700) / (duration * 7)
    elif goal == "gain":

        calories_per_day = tdee+ (target * 7700) / (duration * 7)
    else:
        calories_per_day = tdee

    return calories_per_day
print(daily_calorie_consumption("female",72,156,22,))