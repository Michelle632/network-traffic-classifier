"""
preprocess.py — Load, clean, encode, and scale the NSL-KDD dataset.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler

from columns import COLUMN_NAMES, CATEGORICAL_COLUMNS, to_category


def load_raw(path: str) -> pd.DataFrame:
    """Load a raw NSL-KDD .txt file (no header) into a labeled DataFrame."""
    df = pd.read_csv(path, header=None, names=COLUMN_NAMES)
    return df


def add_targets(df: pd.DataFrame) -> pd.DataFrame:
    """Derive the binary and multi-class targets from the raw 'label' column."""
    df = df.copy()
    df["attack_category"] = df["label"].apply(to_category)
    df["is_attack"] = (df["attack_category"] != "normal").astype(int)
    return df


def encode_features(train_df: pd.DataFrame, test_df: pd.DataFrame):
    """
    One-hot encode categorical columns (fit on train, apply to both so
    columns line up), then standardize all numeric features. Returns
    (X_train, X_test, feature_names).
    """
    train_df = train_df.copy()
    test_df = test_df.copy()

    # Drop columns that aren't model features
    drop_cols = ["label", "difficulty", "attack_category", "is_attack"]
    X_train_raw = train_df.drop(columns=drop_cols)
    X_test_raw = test_df.drop(columns=drop_cols)

    # One-hot encode categoricals; align train/test columns afterward so
    # a service/flag seen only in test doesn't break the feature matrix.
    X_train_enc = pd.get_dummies(X_train_raw, columns=CATEGORICAL_COLUMNS)
    X_test_enc = pd.get_dummies(X_test_raw, columns=CATEGORICAL_COLUMNS)
    X_train_enc, X_test_enc = X_train_enc.align(X_test_enc, join="left", axis=1, fill_value=0)

    feature_names = list(X_train_enc.columns)

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train_enc.values.astype(float))
    X_test = scaler.transform(X_test_enc.values.astype(float))

    return X_train, X_test, feature_names, scaler


def load_dataset(train_path: str, test_path: str):
    """
    Full pipeline: load raw files, derive targets, encode + scale features.

    Returns a dict with X_train, X_test, y_train_bin, y_test_bin,
    y_train_cat, y_test_cat, feature_names, scaler.
    """
    train_df = add_targets(load_raw(train_path))
    test_df = add_targets(load_raw(test_path))

    X_train, X_test, feature_names, scaler = encode_features(train_df, test_df)

    return {
        "X_train": X_train,
        "X_test": X_test,
        "y_train_bin": train_df["is_attack"].values,
        "y_test_bin": test_df["is_attack"].values,
        "y_train_cat": train_df["attack_category"].values,
        "y_test_cat": test_df["attack_category"].values,
        "feature_names": feature_names,
        "scaler": scaler,
        "train_df": train_df,
        "test_df": test_df,
    }


if __name__ == "__main__":
    data = load_dataset("../data/KDDTrain+.txt", "../data/KDDTest+.txt")
    print("X_train shape:", data["X_train"].shape)
    print("X_test shape:", data["X_test"].shape)
    print("\nBinary class balance (train):")
    print(pd.Series(data["y_train_bin"]).value_counts())
    print("\nAttack category balance (train):")
    print(pd.Series(data["y_train_cat"]).value_counts())
    print("\nAttack category balance (test):")
    print(pd.Series(data["y_test_cat"]).value_counts())
