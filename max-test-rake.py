try:
 def println(words=""):
  print(words)
except:
 print("EROR,SYNEX,EROR")
variables = {}
try:
 def variable(name , value):
  variables[name] = value
  
except:
 print("EOR,SYNTEX,EROR")
def run_variable(name):
 return variables[name]
try:
 def inputen(system):
  return input(system)
except:
 print("EROR-SYNTEX-EROR")
try:
 def inten(number):
  return int(input(number))
except:
 print("EROR,SYNTEX,EROR")
try:
 def check(value1 , systemi , value2):
  value1 = run_variable(value1)
  if systemi == "==":
   return value1 == value2
  elif systemi == "!=":
   return value1 != value2
  elif systemi == ">=":
   return value1 >= value2
  elif systemi == "<":
   return value1 < value2
  else:
   print("EROR.syntex-EROR")
except:
   print("EROR-SYNTEX-EROR")
try:
 def while_true(commands):
  while True:
   exec(commands)
except:
 print("EROR-SYNTEX-EROR")

functions = {}

#این دو تا ماله هم هستن
def func(name , code):
 functions[name] = code

def run_func(name , value):
 exec(functions[name] , {"name": value})
#..........