import numpy as np
import matplotlib.pyplot as plt

random_array = np.random.rand(5) # массив из 5 случайных чисел
print(random_array)

plt.scatter(random_array, random_array, color='blue')
plt.show()
