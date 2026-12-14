
import numpy as np

x = np.array([1., 2., 3.])
y = np.array([2., 4., 6.])

learning_rates = [0.001, 0.01, 0.05, 0.1]
iterations = 100

print("GRADIENT DESCENT TESTING")

for rate in learning_rates:
    w = 0.0

    for step in range(iterations):
        residual = w * x - y
        loss = np.mean(residual ** 2)
        gradient = 2 * np.mean(x * residual)
        w -= rate * gradient

    final_loss = np.mean((w * x - y) ** 2)

    print("\nLearning rate:", rate)
    print("Final weight:", round(w, 6))
    print("Final loss:", round(final_loss, 8))

    if final_loss < 0.01:
        print("Test result: PASS")
    else:
        print("Test result: NEEDS IMPROVEMENT")
