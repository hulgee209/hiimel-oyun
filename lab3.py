import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn import metrics

# ----------------------------------------
# 1. Dataset унших
# ----------------------------------------
col_names = [
    'pregnant', 'glucose', 'bp', 'skin',
    'insulin', 'bmi', 'pedigree', 'age', 'label'
]

pima = pd.read_csv("pima-indians-diabetes.csv", header=None, names=col_names)

# ----------------------------------------
# 2. Feature ба label сонгох
# ----------------------------------------
feature_cols = ['pregnant', 'insulin', 'bmi', 'age', 'glucose', 'bp', 'pedigree']
X = pima[feature_cols]   # өгөгдлийн шинж чанарууд
y = pima['label']        # ангилал (0 эсвэл 1)

# ----------------------------------------
# 3. Train / Test хуваах (70% / 30%)
# ----------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=1
)

# ----------------------------------------
# 4. Decision Tree модель
# ----------------------------------------
dt_model = DecisionTreeClassifier(random_state=1)
dt_model.fit(X_train, y_train)

y_pred_dt = dt_model.predict(X_test)
dt_accuracy = metrics.accuracy_score(y_test, y_pred_dt)

# ----------------------------------------
# 5. KNN модель
# ----------------------------------------
knn_model = KNeighborsClassifier(n_neighbors=5)
knn_model.fit(X_train, y_train)

y_pred_knn = knn_model.predict(X_test)
knn_accuracy = metrics.accuracy_score(y_test, y_pred_knn)

# ----------------------------------------
# 6. Үр дүн хэвлэх
# ----------------------------------------
print("=== MODEL EVALUATION ===")
print(f"Decision Tree Accuracy: {dt_accuracy:.4f}")
print(f"KNN Accuracy          : {knn_accuracy:.4f}")

# Аль модель илүү вэ?
if dt_accuracy > knn_accuracy:
    print("👉 Decision Tree модель илүү сайн байна.")
elif knn_accuracy > dt_accuracy:
    print("👉 KNN модель илүү сайн байна.")
else:
    print("👉 Хоёр модель ижил үр дүнтэй байна.")
