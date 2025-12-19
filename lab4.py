import numpy as np
from numpy import unique, where
from sklearn.datasets import make_classification
import matplotlib.pyplot as plt

# -----------------------------
# K-Means from scratch
# -----------------------------
def kmeans_fit(X, k=2, max_iter=100, tol=1e-4, random_state=4):
    """
    X: (n_samples, n_features)
    k: cluster-ийн тоо
    tol: centroid өөрчлөлтийн босго (convergence)
    """
    rng = np.random.default_rng(random_state)

    # 1) Centroid-уудыг санамсаргүйгээр датагаас сонгож эхлүүлэх
    idx = rng.choice(X.shape[0], size=k, replace=False)
    centroids = X[idx].copy()

    for _ in range(max_iter):
        # 2) Assign: өгөгдөл бүр хамгийн ойр centroid руу хуваарилагдана
        # distances shape: (n_samples, k)
        distances = np.linalg.norm(X[:, None, :] - centroids[None, :, :], axis=2)
        labels = np.argmin(distances, axis=1)

        # 3) Update: cluster бүрийн centroid = тухайн cluster-ийн дундаж
        new_centroids = centroids.copy()
        for j in range(k):
            members = X[labels == j]
            if len(members) > 0:
                new_centroids[j] = members.mean(axis=0)
            else:
                # хоосон кластер гарвал дахин нэг цэг сонгоод centroid болгох
                new_centroids[j] = X[rng.integers(0, X.shape[0])]

        # 4) Stop condition: centroid-ийн өөрчлөлт бага бол зогсоно
        shift = np.linalg.norm(new_centroids - centroids)
        centroids = new_centroids
        if shift < tol:
            break

    return centroids, labels

# -----------------------------
# Dataset үүсгэх (жишээтэй адил)
# -----------------------------
X, _ = make_classification(
    n_samples=1000,
    n_features=2,
    n_informative=2,
    n_redundant=0,
    n_clusters_per_class=1,
    random_state=4
)

# -----------------------------
# K-means ажиллуулах
# -----------------------------
k = 2
centroids, yhat = kmeans_fit(X, k=k, max_iter=200, tol=1e-4, random_state=4)

# -----------------------------
# Кластеруудыг зураглах (жишээтэй адил)
# -----------------------------
clusters = unique(yhat)

for cluster in clusters:
    row_ix = where(yhat == cluster)
    plt.scatter(X[row_ix, 0], X[row_ix, 1])

# centroid-уудыг тусад нь тэмдэглэх (optional)
plt.scatter(centroids[:, 0], centroids[:, 1], marker="X", s=200)

plt.title("K-Means (from scratch) clustering")
plt.show()
