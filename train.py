import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

def train(path="model.joblib"):
    X, y = load_iris(return_X_y=True)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=100, random_state=42).fit(Xtr, ytr)
    print("accuracy test:", model.score(Xte, yte))
    joblib.dump(model, path)

if __name__ == "__main__":
    train()
