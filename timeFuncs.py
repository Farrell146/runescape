import time
import random
import pyautogui
import sys
from brainFuncs import *

rhythm = 1.0  # Human "mood" / pacing modifier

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

ERA = {
	"ms": 0.001,               # milliseconds
	"s": 1,                    # seconds
	"min": 60,                 # minutes
	"h": 3_600,                # hours
	"d": 86_400,               # days
	"w": 604_800,              # weeks
	"mon": 2_419_200,          # months (28 days)
	"y": 31_536_000,           # years
	"dec": 315_360_000,        # decades
	"cen": 3_153_600_000,      # centuries
	"mil": 31_536_000_000,     # millennia
	"pla": 5.39e-44,           # planck time
	"au": 2.418884326509e-17,  # atomic unit of time
	"S": 1e-13,                # Svedberg
	"jiffy": 3.336e-11,        # jiffy
	"yoc": 1e-24,              # yoctosecond
	"zep": 1e-21,              # zeptosecond
	"att": 1e-18,              # attosecond
	"fem": 1e-15,              # femtosecond
	"pic": 1e-12,              # picosecond
	"nano": 1e-9,              # nanosecond
	"micro": 1e-6,             # microsecond
	"luna": 2_551_392,         # lunation
	"side": 86_164,            # sidereal day
	"oly": 126_144_000,        # olympiad
	"lus": 157_680_000,        # lustrum
	"ind": 473_040_000,        # indiction
}


def converter(value: float, conversion: str) -> tuple[float, str]:
	from_unit, sep, to_unit = conversion.partition("to")
    
	if not sep or from_unit not in ERA or to_unit not in ERA:
		raise ValueError(f"Invalid conversion format or unknown unit: '{conversion}'")

	seconds = value * ERA[from_unit]
	result = seconds / ERA[to_unit]
   
	return result, to_unit

def delay(ticks):

	global runtime

	ticktime=ticks*tick

	pause = tempo(ticks)

	chktick(ticks)
	pause = buffer(max(ticktime, pause), ticktime)
	runtime += pause
	time.sleep(converter(pause, "mstos"))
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
		intex*= 1 + (converter(random.randint(0, 100), "mstos"))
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
