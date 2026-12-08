import time
import random
from tqdm import tqdm
import pyautogui
import math
import sys

runtime = 0

#config
rhythm = 1.0  # Human "mood" / pacing modifier
avgtime = 5_100
startdelay = 10

def delay(base, maximum, isdelay):

	global runtime
	global rhythm

	rhythm += random.uniform(-0.08, 0.08)
	rhythm = max(0.75, min(1.25, rhythm))

	offset = random.triangular(1, maximum, maximum / 2)

	pause = (base + offset) * rhythm

	roll = random.random()

	if roll < 0.03:
		pause *= 0.65  #fast
	elif roll > 0.97:
		pause *= 1.35  #slow

	if isdelay: #checks delay type
		pyautogui.click()
		pause = buffer(max(600, pause))
		runtime += pause
		time.sleep(pause / 1000)
		pyautogui.click()
	else:
		pause = buffer(max(3000, pause))
		runtime += pause
		time.sleep(pause / 1000)

def rota():
	roll = random.random()

	if roll < 0.01:
		delay(17_999, 18_000, False)

	elif roll < 0.10:
		delay(3_999, 4_000, False)

	else:
		delay(3_000, 1_000, False)
 
def buffer(intex):
	if intex in (600, 3000):
		intex*= (1 + (random.randint(0, 100) / 1000))
	return intex

def avgcnt(cntcnt):
	if cntcnt:
		print("Set Average:", runtime / cntcnt)

def click(count, savecount):

	delay(600, 600, True)

	rota()

	count -= 1
	savecount += 1

	return count, savecount

def timerfunc(x):
	if x < 0:
		print(x, " is not a valid config for start time")
		sys.exit()

	print("Starting. You Have ", x ," seconds to not move your mouse.")
	print("---------")

	countdown=x
	while countdown > 0:
		time.sleep(1)
		countdown-=1
		print("-- ", countdown, " --")

def is_number(value):
	try:
		float(value)
		return True
	except ValueError:
        	return False

def is_rthr():
	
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
 
if __name__ == "__main__":

	rthr = (is_rthr()*3_600_000)-(startdelay*1000)
	
	maxitems=math.floor(rthr/avgtime)

	print("Max amount of items that can be entered: ", maxitems)

	count = is_maxitems(maxitems)

	calcrt = count*avgtime
	
	if rthr<calcrt:
		calcrt = max(0, rthr - avgtime)

	timerfunc(startdelay)
 	
	savecount = 0
	runtime = 0
 
	with tqdm(total=count,desc="Processing",unit="item",dynamic_ncols=True) as pbar:
 
		while count > 0:
 
			count, savecount = click(count, savecount)
 
			pbar.set_postfix(remaining=count, runtime=f"{runtime/60_000:.2f} min", refresh=False)
 
			pbar.update(1)
 
			if runtime >= calcrt:
				tqdm.write("Runtime Exceeded")
				avgcnt(savecount)
				break

		avgcnt(savecount)

print("Set Complete")
