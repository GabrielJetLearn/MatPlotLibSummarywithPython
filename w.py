import matplotlib.pyplot as plt
import  numpy as np

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]


plt.plot(x, y, color='green', linestyle= '-.', marker='o')
plt.plot(x, y, x**2, color='blue', linestyle='--', marker='o')
plt.title("Green Line Plot")
plt.xlabel("Morbius X")
plt.ylabel("Morbius Y")
plt.show()
