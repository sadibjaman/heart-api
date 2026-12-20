import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/heart.csv")
X, y = df.drop(columns="target"), df["target"]

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = RandomForestClassifier(n_estimators=200, random_state=42).fit(X_tr, y_tr)
print("Test accuracy:", round(accuracy_score(y_te, model.predict(X_te)), 3))

joblib.dump(model, "model/heart_model.joblib")
print("Saved model/heart_model.joblib")
