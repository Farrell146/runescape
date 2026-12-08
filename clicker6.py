import time
import random
from tqdm import tqdm
import pyautogui
import math
import sys

runtime = 0
savecount = 0
tick = 600

#config
rhythm = 1.0  # Human "mood" / pacing modifier
avgtime = 5_100

startdelay = 10

def timerfunc(x):
	if isnumber(x):
		if x < 0:
			print(x, " is not a valid config for start time")
			sys.exit()
	
		print("Starting. You Have ", x ," seconds to not move your mouse.")
		print("---------")

		countdown=x
		while countdown > 0:
			time.sleep(1)
			print("-- ", countdown, " --")
			countdown-=1

    	print(x, " is not a valid config for start time")
        sys.exit()

##########

FACTORS = {
	"stoms": 1_000, #seconds to ms
	"mstos": 1 / 1_000, #ms to seconds
	"mintoms": 60_000, #minutes to ms
	"hrtoms": 3_600_000, #hours to ms
	}

def con(ver, ter):
	return ver * FACTORS[ter]

##########

def is_number(value):
	try:
		float(value)
		return True
	except ValueError:
        	return False

##########

def delay(ticks):

	global runtime

	ticktime=ticks*tick

	pause = tempo(ticks)

	chktick(ticks)
	pause = buffer(max(ticktime, pause), ticktime)
	runtime += pause
	time.sleep(con(pause, "mstos"))
	chktick(ticks)

def tempo(ticks):
	
	base = ticks*tick
	maximum = ticks*tick
	
	global rhythm

	rhythm += random.uniform(-0.08, 0.08)
	rhythm = max(0.75, min(1.25, rhythm))

	offset = random.triangular(1, maximum, maximum / 2)

	roll = random.random()

	if roll < 0.03:
		return ((base + offset) * rhythm) * 0.65  #fast
	elif roll > 0.97:
		return ((base + offset) * rhythm) * 1.35  #slow

	return (base + offset) * rhythm

def buffer(intex, ticks):
	if intex in (ticks):
		intex*= 1 + (con(random.randint(0, 100), "mstos"))
	return intex

def chktick(ticks):
	if ticks == 1:
		pyautogui.click()

def rota(cycleamt):
	roll = random.random()

	if roll < 0.01:
		delay(20)

	elif roll < 0.10:
		delay(10)

	else:
		delay(5)
      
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

if __name__ == "__main__":

	rthr = (con(is_nerdlog(), "hrtoms")-(con(startdelay, "stoms")))
	
	maxitems=math.floor(rthr/avgtime)

	print("Max amount of items that can be entered: ", maxitems)

	count = is_maxitems(maxitems)

	calcrt = count*avgtime
	
	if rthr<calcrt:
		calcrt = max(0, rthr - avgtime)

	timerfunc(startdelay)

	with tqdm(total=count,desc="Processing",unit="item",dynamic_ncols=True) as pbar:

		while count > 0:

			count, savecount = ALCH(count, savecount)

			pbar.set_postfix(remaining=count, runtime=f"{runtime/60_000:.2f} min", refresh=False)

			pbar.update(1)

			if runtime >= calcrt:
				tqdm.write("Runtime Exceeded")
				print("Set Average:", runtime / savecnt)
				break

		print("Set Average:", runtime / savecnt)

print("Set Complete")
