import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

df = pd.read_csv("./data/electric.csv")
df = df.dropna()

features = ["avg_temp", "family_member", "kwh"]
X = df[features]
y = df["electric_bill"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

lr = LinearRegression()
rf = RandomForestRegressor(n_estimators=120, random_state=42)

lr.fit(X_train, y_train)
rf.fit(X_train, y_train)

pred_lr = lr.predict(X_test)
pred_rf = rf.predict(X_test)

r2_lr = r2_score(y_test, pred_lr)
r2_rf = r2_score(y_test, pred_rf)

print(f"선형회귀 R2 : {r2_lr:.3f}")
print(f"랜덤포레스트 R2 : {r2_rf:.3f}")

best_model = rf if r2_rf > r2_lr else lr

joblib.dump(best_model, "model.joblib")
print("model.joblib 저장 완료")
print(f"최종 모델 R2 = {max(r2_lr, r2_rf):.3f}")import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

df = pd.read_csv("./data/electric.csv")
df = df.dropna()

features = ["avg_temp", "family_member", "kwh"]
X = df[features]
y = df["electric_bill"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

lr = LinearRegression()
rf = RandomForestRegressor(n_estimators=120, random_state=42)

lr.fit(X_train, y_train)
rf.fit(X_train, y_train)

pred_lr = lr.predict(X_test)
pred_rf = rf.predict(X_test)

r2_lr = r2_score(y_test, pred_lr)
r2_rf = r2_score(y_test, pred_rf)

print(f"선형회귀 R2 : {r2_lr:.3f}")
print(f"랜덤포레스트 R2 : {r2_rf:.3f}")

best_model = rf if r2_rf > r2_lr else lr

joblib.dump(best_model, "model.joblib")
print("model.joblib 저장 완료")
print(f"최종 모델 R2 = {max(r2_lr, r2_rf):.3f}")
