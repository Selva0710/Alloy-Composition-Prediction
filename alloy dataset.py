# Save as generate_data.py (if needed)
import pandas as pd
import numpy as np

np.random.seed(42)
num_samples = 500
batch_weights = np.random.randint(800, 1500, num_samples)

data = []
for batch in batch_weights:
    C_cur = np.round(np.random.uniform(0.4, 0.55), 3)
    C_tar = np.round(np.random.uniform(C_cur + 0.01, min(C_cur + 0.15, 0.6)), 3)
    Mn_cur = np.round(np.random.uniform(1.0, 1.2), 3)
    Mn_tar = np.round(np.random.uniform(Mn_cur + 0.01, min(Mn_cur + 0.1, 1.3)), 3)
    Si_cur = np.round(np.random.uniform(0.2, 0.3), 3)
    Si_tar = np.round(np.random.uniform(Si_cur + 0.01, min(Si_cur + 0.1, 0.35)), 3)
    Cr_cur = np.round(np.random.uniform(0.08, 0.15), 3)
    Cr_tar = np.round(np.random.uniform(Cr_cur + 0.01, min(Cr_cur + 0.1, 0.2)), 3)

    factor = 10
    C_add = round((C_tar - C_cur) * batch * factor, 2)
    Mn_add = round((Mn_tar - Mn_cur) * batch * factor, 2)
    Si_add = round((Si_tar - Si_cur) * batch * factor, 2)
    Cr_add = round((Cr_tar - Cr_cur) * batch * factor, 2)

    row = [batch, C_cur, C_tar, Mn_cur, Mn_tar, Si_cur, Si_tar, Cr_cur, Cr_tar, C_add, Mn_add, Si_add, Cr_add]
    data.append(row)

columns = [
    'Batch_kg', 'C_current', 'C_target', 'Mn_current', 'Mn_target',
    'Si_current', 'Si_target', 'Cr_current', 'Cr_target',
    'C_add', 'Mn_add', 'Si_add', 'Cr_add'
]
df = pd.DataFrame(data, columns=columns)
df.to_csv('synthetic_alloy_data.csv', index=False)
