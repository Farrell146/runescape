pip install pyautogui
pip install tqdm



import time
import random
from tqdm import tqdm
import pyautogui
import math
import sys

runtime = 0
rhythm = 1.0  # Human "mood" / pacing modifier
avgtime = 9_700
startdelay = 10

def delay(base, maximum, isdelay):

	global runtime
	global rhythm

	# Gradual drift in behavior
	rhythm += random.uniform(-0.08, 0.08)
	rhythm = max(0.75, min(1.25, rhythm))

	# Most values near center, fewer at extremes
	offset = random.triangular(1, maximum, maximum / 2)

	pause = (base + offset) * rhythm

	# Rare outlier reactions
	roll = random.random()

	if roll < 0.03:
		pause *= 0.65  #fast
	elif roll > 0.97:
		pause *= 1.35  #slow

	if isdelay: #checks delay type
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
	delay(599, 600, True)
	delay(599, 600, True)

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

def is_maxitems():

	mitems = 0

	while not (0 < mitems):
		print("Enter Items to Alch.")
		mitems = input("Enter: ")
		while not is_number(mitems):
			mitems = input("Numbers only: ")

		mitems = int(mitems)
	
	return mitems
	
	print("---------")
 
if __name__ == "__main__":

	rthr = (is_rthr()*3_600_000)-(startdelay*1000)
	
	maxitems=math.floor(rthr/avgtime)

	print("Max amount of items that can be entered: ", maxitems)

	count = is_maxitems()

	calcrt = count*avgtime #takes average time per item and sets est max time
	
	#attempts to set max items

	while not (0 < count <= maxitems):
		print("Too many items.")
		print("Max items allowed is:", maxitems)

		count = int(input("Try Again: "))
		calcrt = count * avgtime

	#sets calculated time to be the remaining nerd log time if its less than the calc time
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

'''
=========================
VARIABLE REFERENCE
=========================

runtime
  Running total of all delays that have occurred so far (milliseconds).
  Used to track elapsed runtime and determine when to stop.

rhythm
  Global pacing modifier that slowly drifts between 0.75 and 1.25.
  Simulates changes in human speed over time.

base
  Base delay value passed into delay().
  Forms the minimum part of a generated delay before modifiers.

maximum
  Maximum additional random amount used when generating a delay.
  Determines the spread of possible delay values.

isdelay
  Boolean flag passed to delay().
  True = short click delay (600 ms floor).
  False = long rotation delay (3000 ms floor).

offset
  Random value generated using triangular distribution.
  Added to base to create a more natural delay.

pause
  Final calculated delay value in milliseconds.
  Includes rhythm adjustments, random variation, floors, and buffering.

roll
  Random value between 0.0 and 1.0.
  Used for selecting rare fast/slow reactions and rota behavior.

intex
  Input parameter for buffer().
  Receives a delay value and applies slight random inflation to floored values.

rthr
  User-entered runtime limit in hours.
  Converted to milliseconds for calculations.

maxitems
  Maximum number of items that can be processed within the available runtime.
  Calculated using the average estimated time per item.

count
  Number of items remaining to process.
  Decrements by 1 each loop iteration.

calcrt
  Estimated maximum runtime allowed for the current batch of items.
  Used as the stopping threshold for runtime.

countdown
  10-second startup countdown before processing begins.

pbar
  tqdm progress bar object.
  Displays progress, runtime, and remaining items.

avgtime
  configurable variable that effects maxitems and calcrt

savecount
  counts items to provide an average at the end

=========================
FUNCTION REFERENCE
=========================

delay(base, maximum, isdelay)
  Generates a randomized delay, updates runtime,
  and sleeps for the calculated duration.

rota()
  Generates the long delay between item actions using
  weighted random chances for short, medium, or long waits.

buffer(intex)
  Applies a small random multiplier only when a delay
  has been forced to its minimum floor (600 or 3000 ms).

=========================
'''
