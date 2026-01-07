data={

    "python":10,
    "javascript":12,
    "java":16,
    "c++":5,
    "c":9,
    "asp":17
}
srt_data=sorted(data,key=lambda k:data.get(k))
print(srt_data)

employee_salary={
    "james":24000,
    "akhil":50000,
    "clairin":20000,
    "arun":24000,
}
srt_employee=sorted(employee_salary,key=lambda k:employee_salary.get(k),reverse=True)
print(srt_employee)

mark = {
    "clairin": 55,
    "avelin": 66,
    "akhil": 78,
    "abhi": 50
}

srt_mark=sorted(mark,key=lambda k:mark.get(k))
print(srt_mark)

mark = [
    ["clairin", 55],
    ["avelin", 66],
    ["akhil", 78],
    ["abhi", 50]
]
srt_mark=sorted(mark,key=lambda lst:lst[1])
print(srt_mark)

employee_salary = [
    ["james", 24000],
    ["akhil", 50000],
    ["clairin", 20000],
    ["arun", 24000]
]
srt_employee_salary=sorted(employee_salary,key=lambda lst:lst[1])
print(srt_employee_salary)

