
import numpy as np
import matplotlib.pyplot as plt

x = np.array([1., 2., 3.])
y = np.array([2., 4., 6.])

learning_rates = [0.001, 0.01, 0.05, 0.1]
iterations = 100

results = {}

print("GRADIENT DESCENT COMPARISON")

for rate in learning_rates:
    w = 0.0
    losses = []

    for step in range(iterations):
        residual = w * x - y
        loss = np.mean(residual ** 2)
        gradient = 2 * np.mean(x * residual)

        losses.append(loss)
        w -= rate * gradient

    results[rate] = losses

    print("\nLearning rate:", rate)
    print("Learned weight:", round(w, 6))
    print("Final loss:", round(losses[-1], 8))

plt.figure(figsize=(10, 6))

for rate, losses in results.items():
    plt.plot(range(iterations), losses, label=f"Learning rate = {rate}")

plt.xlabel("Iterations")
plt.ylabel("Loss")
plt.title("Gradient Descent Comparison")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("loss_comparison.png")
plt.show()
