def bmi (height_in_cm,weight_in_kg):

    height_in_meter = height_in_cm / 100

    bmi_value= weight_in_kg / (height_in_meter ** 2)

    return round (bmi_value)

print(bmi(156,60))
