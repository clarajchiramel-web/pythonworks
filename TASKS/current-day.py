import datetime

def current_day():
    today = datetime.datetime.now()
    day_name = today.strftime("%A")   
    print("Today's day name is:", day_name)

current_day()