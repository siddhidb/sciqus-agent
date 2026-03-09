import pandas as pd
from sklearn.linear_model import LogisticRegression


def train_weights(csv_file):

    df = pd.read_csv(csv_file)

    X = df.drop("bought", axis=1)
    y = df["bought"]

    model = LogisticRegression()
    model.fit(X, y)

    weights = dict(zip(X.columns, model.coef_[0]))
    bias = model.intercept_[0]

    return weights, bias