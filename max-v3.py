import math
import random
import time
import os
import platform
import uuid
import secrets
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
 exec(functions[name] , globals() , {"name": value})
#..........

def printlen(word):
	return print(len(word))

lists = []

def make_list(name , value):
	lists[name] = value
def append_list(name , value):
	lists[name].append(value)
def get_list(name):
	return lists[name]
def remove_list(name , value):
	lists[name].remove(value)
def all_number(name):
	println(get_list(name))

def random_number(value1 , value2):
	return random.randint(value1 , value2)

def random_random():
	return random.random()

def random_decimal(value1 , value2):
	return random.uniform(value1 , value2)

def str_time():
	return time.strftime()

def wait(value):
	return time.sleep(value)

def tlocal():
	return time.localtime()

def gmt():
	return time.gmtime()

def up_text(names):
	return names.upper()

def low_text(names):
	return names.lower()

class lenard:
	@staticmethod
	def print(name):
		print(len(name))

def sqrt(numbers):
	return math.sqrt(numbers)

class read:
	@staticmethod
	def file(name_file):
		return open(name_file , "r")
		
def mk_dir(name___file):
	return os.mkdir(name___file)

def de_dir(nameile):
	return os.rmdir(nameile)


def inputinter(w):
	return input(w)

def p(write):
	return print(write)

class pw():
	@staticmethod
	def pow(number):
		return math.pow(number)

class __math__:
	@staticmethod
	def fmod(n):
		return math.fmod(n)

class _sinos_:
	@staticmethod
	def sin(nn):
		return math_sin(nn)

class math:
	@staticmethod
	def trn(nnn):
		return math.trunc(nnn)

class cosinos:
	@staticmethod
	def number(a):
		return math.cos(a)

class remove:
	@staticmethod
	def file(d):
		return os.remove(d)

class t:
	@staticmethod
	def mktime():
		return time.mktime()

def time_perf():
	return time.perf_counter()

def max_versian():
	print("max-v1")

def my_system():
	print("System" , platform.system())

def __system__version():
	print("version" , platform.version())

def __ARCH__():
	print("Arch" , platform.architecture())

def __MACHINE__():
	print("machine" , platform.machine())

def ___NODE___():
	print("Node" , platform.node())

def __U__():
	print(platform.uname)

def mk__uuid_sy():
	return uuid.uuid1()

def mk_uuid():
	return uuid.uuid4()

def sc_number(vv):
	return secrets.randbelow(vv)

def sc_mktoken(va):
	return secrets.token_hex(va)

class ___univer___:
	@staticmethod
	def s(number):
		for s in range(number):
			print(s)

class __add__:
	@staticmethod
	def U(number1 , number2):
		return number1 + number2

def ___p___(num1 , num2):
	return num1 - num2

def lard__px_checkdnd(n , n1):
	return n * n1

def 