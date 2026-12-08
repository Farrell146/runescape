from tqdm import tqdm
from timeFuncs import *
from brainFuncs import *

#config
avgtime = 5_100 #ms
startdelay = 10
runtime = 0
savecount = 0
tick = 600

if __name__ == "__main__":

	initAlch(startdelay)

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
