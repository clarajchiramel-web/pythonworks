"""
identity operator (is)
"""
person_fron_thrissur ="clairin"
person_fron_kochi ="clairin"

print(person_fron_thrissur==person_fron_kochi)#true

print(person_fron_thrissur is person_fron_kochi)#true

person_list_from_thrissur =["clairin"]
person_list_from_kochi =["clairin"]

print(person_list_from_thrissur==person_list_from_kochi)#true

print(person_list_from_thrissur is person_list_from_kochi)#false

#is incase of string there is a exception
#== to compara the values
