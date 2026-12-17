import sys
import math

ORANGE = "\033[38;5;208m"
RESET = "\033[0m"

def read_thetas():
	try:
		with open("thetas.txt", "r") as f:
			lines = f.read().splitlines()
		theta0 = float(lines[0])
		theta1 = float(lines[1])
		return theta0, theta1
	except FileNotFoundError:
		return 0.0, 0.0
	except (ValueError, IndexError):
		print("Error: thetas file corrupted, using 0 and 0")
		return 0.0, 0.0
	

def read_mileage():
	try:
		mileage_input = input("Please enter a mileage: ").replace(" ", "")
		mileage = float(mileage_input)
		if mileage < 0:
			print("Error: mileage cannot be negative")
			sys.exit(1)
		if not math.isfinite(mileage):
			print("Error: mileage cannot be nan or inf")
			sys.exit(1)
		return mileage
	except ValueError:
		print("Error: mileage must be a number")
		sys.exit(1)
	except EOFError:
		sys.exit(1)
	except KeyboardInterrupt:
		sys.exit(1)


def estimate_price(theta0, theta1, mileage):
	return theta0 + (theta1 * mileage)


def main():
	thetas = read_thetas()
	mileage = read_mileage()
	if thetas[0] == 0 and thetas[1] == 0:
		print(f"{ORANGE}Warning: model not trained yet, run train.py first{RESET}")
	price = estimate_price(thetas[0], thetas[1], mileage)
	if price < 0:
		print("Warning: mileage too high, the model predicts no value")

	print("Estimated price:", format(price, ".2f"))

if __name__ == "__main__":
	main()