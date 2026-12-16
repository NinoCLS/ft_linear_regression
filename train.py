import sys
import math
from prediction import estimate_price

DATA_FILE = "data.csv"
LEARNING_RATE = 0.1
ITERATIONS = 1000
THETAS_FILE = "thetas.txt"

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
		print("Error: invalid number in data.csv")
		sys.exit(1)
	except IndexError:
		print("Error: each line must contain mileage and a price")
		sys.exit(1)
	if not mileages:
		print("Error: data.csv contains no data")
		sys.exit(1)
	return mileages, prices


def get_mean(values):
	return sum(values) / len(values)

#calcule l ecart type (cb les kilometrages s eloignent en moyenne de leur moyenne)
def std(values):
	squares = []
	mean = get_mean(values)
	for value in values:
		squares.append((value - mean) ** 2)
	variance = get_mean(squares)
	return math.sqrt(variance)

# mu centre les donnees sur 0 / sigma les met a l'echelle
def standardize(values, mu, sigma):
	standardized = []
	for value in values:
		standardized.append((value - mu) / sigma)
	return standardized



# « gradient_step calcule un pas de descente à partir des erreurs actuelles. En répétant ce pas, les thetas convergent vers la droite des moindres carrés, celle qui minimise l'erreur quadratique moyenne entre les prix prédits et les vrais prix. »
# learning_rate = taille du pas 
def gradient_step(theta0, theta1, mileages, prices, learning_rate):
	t0_error = 0
	t1_error = 0

	for i in range(len(mileages)):
		mileage = mileages[i]
		price = prices[i]
		prediction = estimate_price(theta0, theta1, mileage)
		error = prediction - price
		t0_error += error
		t1_error += error * mileage

	m = len(mileages)
	tmp0 = learning_rate * t0_error / m
	tmp1 = learning_rate * t1_error / m
	
	return tmp0, tmp1


# verifie que l erreur baisse pendant l entrainement 
def compute_mse(theta0, theta1, mileages, prices):
	sum_squared_errors = 0

	for i in range(len(mileages)):
		prediction = estimate_price(theta0, theta1, mileages[i])
		error = prediction - prices[i]
		sum_squared_errors += error ** 2

	return sum_squared_errors / len(mileages)


# repete gradient step jusqu'a positionner la droite au bon endroit
def train(mileages, prices, learning_rate, iterations):
	theta0 = 0
	theta1 = 0

	for i in range(iterations):
		tmp0, tmp1 = gradient_step(theta0, theta1, mileages, prices, learning_rate)
		theta0 -= tmp0
		theta1 -= tmp1
	
		if i % 100 == 0:
			mse = compute_mse(theta0, theta1, mileages, prices)
			print(f"iteration {i}: mse = {mse:.2f}")
	
	return theta0, theta1


def denomarlize(theta0_std,  theta1_std, mu, sigma):
	theta1 = theta1_std / sigma
	theta0 = theta0_std - theta1 * mu

	return theta0, theta1


def save_thetas(theta0, theta1):
	try:
		with open(THETAS_FILE, "w") as f:
			f.write(str(theta0))
			f.write("\n")
			f.write(str(theta1))
	except OSError:
		print("Error: cannot write thetas.txt")
		sys.exit(1)


def main():
	mileages, prices = read_data()

	mu = get_mean(mileages)
	sigma = std(mileages)
	if sigma == 0:
		print("Error: all mileages are identical, cannot train")
		sys.exit(1)

	standardized_mileages = standardize(mileages, mu, sigma)
	t0_std, t1_std = train(standardized_mileages, prices, LEARNING_RATE, ITERATIONS)
	t0, t1 = denomarlize(t0_std, t1_std, mu, sigma)
	save_thetas(t0, t1)
	

if __name__ == "__main__":
	main()