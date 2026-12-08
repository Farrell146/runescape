import math
from timeFuncs import *

def is_number(value):
	try:
		float(value)
		return True
	except ValueError:
        	return False
      
def ALCH(count, savecount):

	delay(1)

	rota()

	count -= 1
	savecount += 1

	return count, savecount

def is_nerdlog():
	
	nerd = 0
	print("How many hours do you have before nerd log?")

	while not (0 < nerd <= 6):
		print("Enter Runtime. Up to 6 hours required.")
		nerd = input("Enter: ")
		while not is_number(nerd):
			nerd = input("Numbers only: ")

		nerd = float(nerd)
		
	return nerd

def is_maxitems(roof):

	mitems = 0
	print("Max items available: ", roof)

	while not (0 < mitems <= roof):
		mitems = input("Requested Alchables: ")
		while not is_number(mitems):
			mitems = input("Numbers only: ")

		mitems = int(mitems)

		if mitems > roof:
			print("Too many items entered. Maximum allowed: ", roof)
			print("Please try again.")
	
	print("---------")
	return mitems

def initAlch()

	rthr = (converter(is_nerdlog(), "htoms")-(converter(startdelay, "stoms")))
	
	maxitems=math.floor(rthr/avgtime)

	print("Max amount of items that can be entered: ", maxitems)

	count = is_maxitems(maxitems)

	calcrt = count*avgtime
	
	if rthr<calcrt:
		calcrt = max(0, rthr - avgtime)

	timerfunc(startdelay)
