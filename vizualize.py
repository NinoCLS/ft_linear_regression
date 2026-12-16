import matplotlib.pyplot as plt

from train import read_data
from prediction import read_thetas, estimate_price


def main():
	mileages, prices = read_data()
	theta0, theta1 = read_thetas()

	if theta0 == 0 and theta1 == 0:
		print("Warning: model not trained, run train.py first")

	x_start = min(mileages)
	x_end = max(mileages)
	price_start = estimate_price(theta0, theta1, x_start)
	price_end = estimate_price(theta0, theta1, x_end)

	plt.scatter(mileages, prices, label="Data")
	plt.plot([x_start, x_end], [price_start, price_end], color="red", label="linear regression")

	plt.xlabel("Mileage (km)")
	plt.ylabel("Price ($)")
	plt.title("Car price as a function of mileage")
	plt.legend()
	plt.savefig("graph.png")
	plt.show()

if __name__ == "__main__":
	main()