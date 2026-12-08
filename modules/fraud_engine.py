import pandas as pd
from sklearn.naive_bayes import GaussianNB
class FraudEngine:
    def __init__(self):
        self.model = GaussianNB()
        self.is_trained = False
    def train(self, df: pd.DataFrame):
        X = df[['amount', 'hour', 'velocity', 'is_new_device']]
        y = df['is_fraud']
        self.model.fit(X, y)
        self.is_trained = True
        return "Model Trained!"
    def predict_risk(self, amount: float, hour: int, velocity: int, is_new_device: int):
        if not self.is_trained:
            return 50.0, "Model Not Trained!"
        proba = self.model.predict_proba([[amount, hour, velocity, is_new_device]])[0]
        fraud_prob = float(proba[1] * 100)
        if fraud_prob >= 85:
            label = "HIGH RISK - BLOCK"
        elif fraud_prob >= 50:
            label = "MEDIUM RISK - VERIFY"
        else:
            label = "LOW RISK - SAFE"
        return round(fraud_prob, 2), label
    def explain(self, amount, hour, velocity, is_new_device):
        reasons = []
        if amount > 50000:
            reasons.append(f"Amount Rs.{amount} - High")
        if hour < 5:
            reasons.append(f"Time {hour}:00 AM - Odd Hour")
        if velocity > 5:
            reasons.append(f"{velocity} transactions - Velocity High!")
        if is_new_device == 1:
            reasons.append("New Device")
        if not reasons:
            reasons.append("No suspicious pattern")
        return reasons
