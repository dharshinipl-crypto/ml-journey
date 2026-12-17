import numpy as np
accuracies=np.array([0.72,0.85,0.88,0.65,0.92])
print(accuracies.shape)
print(np.mean(accuracies))
print(np.min(accuracies))
print(np.max(accuracies))
print(f"scores greater than 0.80 {accuracies[accuracies>=0.80]}")