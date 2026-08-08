import numpy as np
baseline=np.array([.81,.83,.82,.80,.84])
proposed=np.array([.89,.90,.88,.91,.90])
print("Baseline mean:",baseline.mean())
print("Proposed mean:",proposed.mean())
print("Mean improvement:",proposed.mean()-baseline.mean())
