"""Reproduce the 80/20 split, score the estimator and export its parameters."""
import argparse
import json
import joblib
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from data_analysis import ROOT, FEATURES, TARGET, read_clean


def metrics(actual, predicted):
    mse = mean_squared_error(actual, predicted)
    return dict(mae=mean_absolute_error(actual, predicted), mse=mse,
                rmse=float(np.sqrt(mse)), r2=r2_score(actual, predicted))


def train(df):
    x, test, y, actual = train_test_split(df[FEATURES], df[TARGET], test_size=.2, random_state=42)
    estimator = LinearRegression().fit(x, y)
    pred = estimator.predict(test)
    model = dict(features=FEATURES, intercept=float(estimator.intercept_),
                 weights=estimator.coef_.tolist(), train=len(x), test=len(test),
                 regression=metrics(actual, pred),
                 baseline=metrics(actual, np.full(len(actual), y.mean())))
    return estimator, model, actual, pred


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    estimator, model, actual, predictions = train(read_clean(ROOT/"cleaned_data.csv"))
    joblib.dump(estimator, ROOT/"model.pkl")
    output = json.dumps(model, indent=2, allow_nan=False)
    (ROOT/"docs"/"model.json").write_text(output+"\n", encoding="utf-8")
    print(output)
    if args.plot:
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 5))
        ax.scatter(actual, predictions, alpha=.35, color="#5540c4")
        ax.plot([actual.min(), actual.max()], [actual.min(), actual.max()], "--", c="gray")
        ax.set(xlabel="Actual score", ylabel="Estimated score", title="Held-out exam scores")
        fig.savefig(ROOT/"model_evaluation.png", bbox_inches="tight", dpi=150)
