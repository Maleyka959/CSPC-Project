"""MAGIC classification (PW4 A6-A8): KNN, decision tree, metrics, thresholds, importance."""
from __future__ import annotations

import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from .io_tabular import MAGIC_FEATURES, MAGIC_CLASS

SEED = 42


def _split(df: pd.DataFrame):
    X = df[MAGIC_FEATURES]
    y = (df[MAGIC_CLASS] == "g").astype(int)
    return train_test_split(X, y, test_size=0.2, random_state=SEED, stratify=y)


def knn_depth_sweep(df: pd.DataFrame) -> pd.DataFrame:
    Xtr, Xte, ytr, yte = _split(df)
    rows = []
    for k in [1, 3, 5, 7, 15, 25, 51, 101]:
        m = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k)).fit(Xtr, ytr)
        rows.append({"model": "knn", "param": k,
                     "train_acc": m.score(Xtr, ytr), "test_acc": m.score(Xte, yte)})
    for d in [1, 2, 3, 4, 5, 6, 8, None]:
        t = DecisionTreeClassifier(criterion="entropy", max_depth=d, random_state=0).fit(Xtr, ytr)
        rows.append({"model": "tree", "param": -1 if d is None else d,
                     "train_acc": t.score(Xtr, ytr), "test_acc": t.score(Xte, yte)})
    return pd.DataFrame(rows)


def final_models(df: pd.DataFrame, k: int = 5, depth: int = 4):
    Xtr, Xte, ytr, yte = _split(df)
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k)).fit(Xtr, ytr)
    tree = DecisionTreeClassifier(criterion="entropy", max_depth=depth, random_state=0).fit(Xtr, ytr)
    metrics, thresholds, importances = [], [], []
    for name, m in (("knn", knn), ("tree", tree)):
        pred = m.predict(Xte)
        tn, fp, fn, tp = confusion_matrix(yte, pred, labels=[0, 1]).ravel()
        metrics.append({"model": name, "TP": tp, "FP": fp, "FN": fn, "TN": tn,
                        "accuracy": accuracy_score(yte, pred),
                        "precision": precision_score(yte, pred),
                        "recall": recall_score(yte, pred),
                        "f1": f1_score(yte, pred)})
        proba = m.predict_proba(Xte)[:, 1]
        for t in (0.3, 0.5, 0.7, 0.9):
            p = (proba >= t).astype(int)
            thresholds.append({"model": name, "threshold": t,
                               "precision": precision_score(yte, p, zero_division=0),
                               "recall": recall_score(yte, p, zero_division=0)})
        perm = permutation_importance(m, Xte, yte, scoring="f1", n_repeats=20, random_state=0)
        for f, mean, std in zip(MAGIC_FEATURES, perm.importances_mean, perm.importances_std):
            importances.append({"model": name, "feature": f,
                                "importance_mean": mean, "importance_std": std})
    return pd.DataFrame(metrics), pd.DataFrame(thresholds), pd.DataFrame(importances)
