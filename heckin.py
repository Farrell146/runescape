import numpy as np

rows, cols = 27, 2
era = np.zeros((rows, cols), dtype=object)

era[0] = ["ms", 0.001] #ms
era[1] = ["s", 1] #seconds
era[2] = ["min", 60] #minutes
era[3] = ["h", 3_600] #hours
era[4] = ["d", 86_400] #days
era[5] = ["w", 604_800] #weeks
era[6] = ["mon", 2_419_200] #months
era[7] = ["y", 31_536_000] #years
era[8] = ["dec", 315_360_000] #decades
era[9] = ["cen", 3_153_600_000] #centuries
era[10] = ["mil", 31_536_000_000] #millenia
era[11] = ["pla", 5.39e-44] #planck
era[12] = ["au", 2.418884326509e-17] #atomic
era[13] = ["S", 10e-13] #Svedberg
era[14] = ["jiffy", 3.336e-11] #jiffy
era[15] = ["yoc", 1e-24] #yoctosecond
era[16] = ["zep", 1e-21] #Zeptosecond
era[17] = ["att", 1e-18] #Attosecond 
era[18] = ["fem", 1e-15] #Femtosecond 
era[19] = ["pic", 1e-12] #Picosecond
era[20] = ["nano", 1e-9] #Nanosecond
era[21] = ["micro", 1e-6] #Nanosecond
era[22] = ["luna", 2_551_392] #Lunation
era[23] = ["side", 86_164] #Sidereal
era[24] = ["oly", 126_144_000] #Olympiad
era[25] = ["lus", 157_680_000] #Lustrum
era[26] = ["ind", 473_040_000] #Indiction

def eggs(greens, beans):
	a = 0
	b = 0
	c = ""

	for i in range(len(era)):
		if era[i, 0] == greens:
			a = era[i, 1]
		if era[i, 0] == beans:
			b = era[i, 1]
			c = era[i, 0]

	return a, b, c

def gettimes(text):

    # Find the index of the first occurrence of "to"
    idx = text.find("to")
    if idx == -1:
        return None, None  # "to" not found

    # Ensure there are characters before and after
    before_len = min(idx, len(text) - 1)  # avoid negative length
    after_start = idx + 2  # skip "to"

    before = text[:before_len] if before_len > 0 else ""
    after = text[after_start:] if after_start < len(text) else ""

    return before, after

def con(ver, ter):

	firtext, sectext = gettimes(ter)
	conv1, conv2, unit = eggs(firtext, sectext)
	tomatoes = (ver*conv1)/conv2
	return tomatoes, unit

	
	
