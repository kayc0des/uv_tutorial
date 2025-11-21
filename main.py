import numpy as np
import pandas as pd

# Print pandas version
print("Pandas version:", pd.__version__)

data = np.array([1, 2, 3, 4, 5])

squared = data ** 2
mean_val = np.mean(squared)

print("Original:", data)
print("Squared:", squared)
print("Mean of squared values:", mean_val)
