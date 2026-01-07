"""
errorhandling:

1.syntax error
2.logical error
3.runtime error(exception)zerodivision,filenotfound,key,value
block
  try:(doubtful codes)
  except:(handling code)
  finally:(clean up process)

keywords
  raise(custom error throw)
  assert(debuging)
"""

num1=int(input("enter num1"))
num2=int(input("enter num2"))

try:
    result=num1/num2
    print(result)
except Exception as e:
    print(e)
print("file operation")
print("database commit")    

