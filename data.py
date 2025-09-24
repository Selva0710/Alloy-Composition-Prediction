import pandas as pd
import numpy as np

# Define number of samples
num_samples = 500
np.random.seed(42)

# Generate synthetic current and target % for each element
data = {
    'C_current': np.random.uniform(0.3, 0.5, num_samples),
    'C_target': np.random.uniform(0.5, 0.6, num_samples),
    'Mn_current': np.random.uniform(1.0, 1.2, num_samples),
    'Mn_target': np.random.uniform(1.1, 1.3, num_samples),
    'Si_current': np.random.uniform(0.2, 0.3, num_samples),
    'Si_target': np.random.uniform(0.25, 0.35, num_samples),
    'Cr_current': np.random.uniform(0.05, 0.15, num_samples),
    'Cr_target': np.random.uniform(0.1, 0.2, num_samples),
}

df = pd.DataFrame(data)

# Calculate % difference
df['C_diff'] = df['C_target'] - df['C_current']
df['Mn_diff'] = df['Mn_target'] - df['Mn_current']
df['Si_diff'] = df['Si_target'] - df['Si_current']
df['Cr_diff'] = df['Cr_target'] - df['Cr_current']

# Simulate alloy addition amounts (target variables in kg)
# Assumption: addition (kg) = difference (%) × batch size (assume 1000 kg batch)
batch_size = 1000
df['C_add'] = df['C_diff'] * batch_size * np.random.uniform(0.8, 1.2, num_samples)
df['Mn_add'] = df['Mn_diff'] * batch_size * np.random.uniform(0.8, 1.2, num_samples)
df['Si_add'] = df['Si_diff'] * batch_size * np.random.uniform(0.8, 1.2, num_samples)
df['Cr_add'] = df['Cr_diff'] * batch_size * np.random.uniform(0.8, 1.2, num_samples)
