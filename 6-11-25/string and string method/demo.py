"""class string:
     def casefold
     def capitilize
     def isdigit
     def isalpha
     def isalnum
     def strip
     def lstrip
     def rstrip
     def split
     dep rfind(substring)
     def find(substring)
     def index(substring)
     def count(substring)"""
     

company_name="luminar"
print(company_name.capitalize())#first letter in upper case
company_name="LUMINAR"
print(company_name.casefold())#all letters in lower case
company_name="luminar"
print(company_name.isalpha())#return true if string object is a alphabet else return false
company_name="luminar123"
print(company_name.isalnum())#return true if string object is a alphabat and number else  false
text="123"
print(text.isdigit())#return true if string object is a digit else return false
text="python programming python programming is simple"
print(text.index("on"))#retrun index position of first occurance of string else retrun error
text="python programming python programming is simple"
print(text.find("on"))#retrun find position of first occurance of string else retrun -1
text="python programming python programming is simple"
print=(text.rfind("ing"))#retrun last position of string
word="$biriyani$"
print(word.strip("#"))
text="python , is , a dynamically , typed , language"
words=text.split(",")
print(words)
