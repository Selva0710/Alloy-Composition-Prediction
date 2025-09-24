# Save as train_model.py
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
df = pd.read_csv('synthetic_alloy_data.csv')

# Features and Targets
X = df[['Batch_kg', 'C_current', 'C_target', 'Mn_current', 'Mn_target',
        'Si_current', 'Si_target', 'Cr_current', 'Cr_target']]

y = df[['C_add', 'Mn_add', 'Si_add', 'Cr_add']]  # Multi-output regression

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, 'alloy_model.pkl')
print("✅ Model saved as 'alloy_model.pkl'")
