import sys
# read_data renvoie 2 listes : kilometrages et prix

DATA_FILE = "data.csv"

def read_data():
	mileages = []
	prices = []

	try: 
		with open(DATA_FILE, "r") as f:
			if next(f, None) is None:
				print("Error: data.csv contains no data")
				sys.exit(1)
			for line in f:
				if not line.strip():
					continue
				values = line.split(',')
				mileages.append(float(values[0]))
				prices.append(float(values[1]))
	except FileNotFoundError:
		print("Error: data.csv not found")
		sys.exit(1)
	except ValueError:
		print("Error: invalid numbrer in data.csv")
		sys.exit(1)
	except IndexError:
		print("Error: each line musst contain mileage and a price")
		sys.exit(1)
	return mileages, prices

def main():
	mileages, prices = read_data()
	print(mileages, prices)



if __name__ == "__main__":
	main()