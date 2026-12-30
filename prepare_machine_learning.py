import pandas as pd

# Load integrated dataset
data = pd.read_csv(
    "minas_gerais_integrated_mineral_geological_data.csv"
)

# Create binary target
data["Gold_present"] = (
    data["Gold_records"] > 0
).astype(int)

# Check target distribution
print("Gold occurrence classification:")
print(data["Gold_present"].value_counts())

print("\nPercentage distribution:")
print(
    data["Gold_present"]
    .value_counts(normalize=True) * 100
)

# Check gold occurrence records
print("\nGold records statistics:")
print(data["Gold_records"].describe())

# Check geological features
print("\nGeological feature statistics:")
print(
    data[
        [
            "Geological_units",
            "Different_lithologies",
            "Average_min_age",
            "Average_max_age"
        ]
    ].describe()
)

import sklearn

print("Scikit-learn version:", sklearn.__version__)

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix
)

# Select geological features
X = data[
    [
        "Geological_units",
        "Different_lithologies",
        "Average_min_age",
        "Average_max_age"
    ]
]

# Define target
y = data["Gold_present"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

# Create the machine-learning pipeline
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(
        class_weight="balanced",
        random_state=42,
        max_iter=1000
    )
)

# Train the model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
print("\nAccuracy:", accuracy_score(y_test, y_pred))

print(
    "Balanced accuracy:",
    balanced_accuracy_score(y_test, y_pred)
)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.metrics import make_scorer, precision_score, recall_score, f1_score

# Create five stratified folds
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# Define evaluation metrics
scoring = {
    "balanced_accuracy": "balanced_accuracy",
    "precision": make_scorer(precision_score, zero_division=0),
    "recall": make_scorer(recall_score, zero_division=0),
    "f1": make_scorer(f1_score, zero_division=0)
}

# Evaluate the model using cross-validation
cv_results = cross_validate(
    model,
    X,
    y,
    cv=cv,
    scoring=scoring
)

print("\nFive-fold cross-validation results:")

for metric in scoring:
    scores = cv_results["test_" + metric]
    print(
        metric,
        "Mean:", round(scores.mean(), 3),
        "Std:", round(scores.std(), 3)
    )

from sklearn.dummy import DummyClassifier

# Create a simple baseline model
baseline = DummyClassifier(strategy="most_frequent")

# Evaluate baseline using the same cross-validation
baseline_results = cross_validate(
    baseline,
    X,
    y,
    cv=cv,
    scoring=scoring
)

print("\nBaseline model results:")

for metric in scoring:
    scores = baseline_results["test_" + metric]

    print(
        metric,
        "Mean:", round(scores.mean(), 3),
        "Std:", round(scores.std(), 3)
    )

from sklearn.ensemble import RandomForestClassifier

# Create Random Forest model
rf_model = RandomForestClassifier(
    n_estimators=200,
    class_weight="balanced",
    random_state=42,
    min_samples_leaf=3
)

# Evaluate using five-fold cross-validation
rf_results = cross_validate(
    rf_model,
    X,
    y,
    cv=cv,
    scoring=scoring
)

print("\nRandom Forest results:")

for metric in scoring:
    scores = rf_results["test_" + metric]

    print(
        metric,
        "Mean:", round(scores.mean(), 3),
        "Std:", round(scores.std(), 3)
    )

# Examine Logistic Regression coefficients

logistic_model = model.named_steps["logisticregression"]

feature_names = X.columns

print("\nLogistic Regression coefficients:")

for feature, coefficient in zip(
    feature_names,
    logistic_model.coef_[0]
):
    print(feature, ":", round(coefficient, 4))

# Examine correlations between geological features

print("\nGeological feature correlation matrix:")

print(
    X.corr().round(3)
)

# Logistic Regression with reduced geological features

X_reduced = data[
    [
        "Geological_units",
        "Average_min_age"
    ]
]

# Split the reduced dataset
X_train_reduced, X_test_reduced, y_train_reduced, y_test_reduced = train_test_split(
    X_reduced,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create a new Logistic Regression pipeline
reduced_model = make_pipeline(
    StandardScaler(),
    LogisticRegression(
        class_weight="balanced",
        random_state=42,
        max_iter=1000
    )
)

# Evaluate using the same five-fold cross-validation
reduced_results = cross_validate(
    reduced_model,
    X_reduced,
    y,
    cv=cv,
    scoring=scoring
)

print("\nReduced Logistic Regression results:")

for metric in scoring:
    scores = reduced_results["test_" + metric]

    print(
        metric,
        "Mean:", round(scores.mean(), 3),
        "Std:", round(scores.std(), 3)
    )

# Train the reduced model on training data
reduced_model.fit(X_train_reduced, y_train_reduced)

# Calculate probabilities for the test data
y_prob = reduced_model.predict_proba(X_test_reduced)[:, 1]

print("\nFirst 10 predicted probabilities:")

print(y_prob[:10].round(3))

from sklearn.metrics import precision_score, recall_score, f1_score

# Test different classification thresholds

thresholds = [0.3, 0.5, 0.7]

print("\nThreshold comparison:")

for threshold in thresholds:

    y_threshold_pred = (
        y_prob >= threshold
    ).astype(int)

    print("\nThreshold:", threshold)

    print(
        "Precision:",
        round(precision_score(
            y_test_reduced,
            y_threshold_pred,
            zero_division=0
        ), 3)
    )

    print(
        "Recall:",
        round(recall_score(
            y_test_reduced,
            y_threshold_pred,
            zero_division=0
        ), 3)
    )

    print(
        "F1-score:",
        round(f1_score(
            y_test_reduced,
            y_threshold_pred,
            zero_division=0
        ), 3)
    )

# SPATIAL CROSS-VALIDATION

import numpy as np
from pyproj import Transformer
from sklearn.model_selection import StratifiedGroupKFold

# Convert longitude and latitude into projected coordinates
transformer = Transformer.from_crs(
    "EPSG:4326",
    "EPSG:5880",
    always_xy=True
)

x_m, y_m = transformer.transform(
    data["Longitude"].to_numpy(),
    data["Latitude"].to_numpy()
)

# Define geographical block size: 100 km
block_size = 100000

# Assign each municipality to a geographical block
block_x = np.floor(x_m / block_size).astype(int)
block_y = np.floor(y_m / block_size).astype(int)

groups = np.array([
    f"{x}_{y}"
    for x, y in zip(block_x, block_y)
])

print("\nSPATIAL BLOCK INFORMATION")
print("Total municipalities:", len(data))
print("Number of spatial blocks:", len(np.unique(groups)))

# Create five spatially separated folds
spatial_cv = StratifiedGroupKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# Inspect each fold
print("\nSPATIAL FOLD DISTRIBUTION")

for fold, (train_idx, test_idx) in enumerate(
    spatial_cv.split(X_reduced, y, groups),
    start=1
):
    print(f"\nFold {fold}")
    print("Training municipalities:", len(train_idx))
    print("Testing municipalities:", len(test_idx))
    print("Training positive cases:", int(y.iloc[train_idx].sum()))
    print("Testing positive cases:", int(y.iloc[test_idx].sum()))

# Evaluate the reduced Logistic Regression model
spatial_results = cross_validate(
    reduced_model,
    X_reduced,
    y,
    groups=groups,
    cv=spatial_cv,
    scoring=scoring
)

print("\nSPATIAL CROSS-VALIDATION RESULTS")

for metric in scoring:
    scores = spatial_results["test_" + metric]

    print(
        metric,
        "Mean:", round(scores.mean(), 3),
        "Std:", round(scores.std(), 3)
    )

# INDIVIDUAL SPATIAL FOLD PERFORMANCE

print("\nINDIVIDUAL SPATIAL FOLD RESULTS")

for fold, (train_idx, test_idx) in enumerate(
    spatial_cv.split(X_reduced, y, groups),
    start=1
):

    # Train model on this fold
    reduced_model.fit(
        X_reduced.iloc[train_idx],
        y.iloc[train_idx]
    )

    # Predict unseen geographical blocks
    predictions = reduced_model.predict(
        X_reduced.iloc[test_idx]
    )

    # Calculate evaluation metrics
    actual = y.iloc[test_idx]

    print(f"\nFold {fold}")

    print(
        "Balanced accuracy:",
        round(balanced_accuracy_score(actual, predictions), 3)
    )

    print(
        "Precision:",
        round(precision_score(actual, predictions, zero_division=0), 3)
    )

    print(
        "Recall:",
        round(recall_score(actual, predictions, zero_division=0), 3)
    )

    print(
        "F1-score:",
        round(f1_score(actual, predictions, zero_division=0), 3)
    )

# ANALYSE GEOGRAPHICAL BLOCKS

block_summary = pd.DataFrame({
    "Block": groups,
    "Gold_present": y.to_numpy()
})

block_summary = (
    block_summary
    .groupby("Block")
    .agg(
        Municipalities=("Gold_present", "size"),
        Gold_positive=("Gold_present", "sum")
    )
    .reset_index()
)

print("\nGEOGRAPHICAL BLOCK SUMMARY")

print("Total blocks:", len(block_summary))

print("\nLargest blocks:")
print(
    block_summary
    .sort_values("Municipalities", ascending=False)
    .head(10)
)

print("\nBlocks with no recorded gold occurrences:")
print(
    (block_summary["Gold_positive"] == 0).sum()
)

print("\nBlocks with recorded gold occurrences:")
print(
    (block_summary["Gold_positive"] > 0).sum()
)


# VISUALIZE GEOGRAPHICAL BLOCKS

import geobr
import matplotlib.pyplot as plt

# Load Minas Gerais municipality boundaries
mg = geobr.read_municipality(
    code_muni="MG",
    year=2022
)

# EXPORT MUNICIPAL BOUNDARIES FOR QGIS

mg.to_file(
    "minas_gerais_municipalities.gpkg",
    driver="GPKG"
)

print("Municipal boundaries exported for QGIS!")

# Prepare municipality names for matching
mg["MUNICIPIO_KEY"] = (
    mg["name_muni"].str.strip().str.upper()
)

block_data = data.copy()

block_data["MUNICIPIO_KEY"] = (
    block_data["MUNICIPIO"].str.strip().str.upper()
)

block_data["Block"] = groups

# First join: attach geographical block to each municipality
block_map = mg.merge(
    block_data[["MUNICIPIO_KEY", "Block"]],
    on="MUNICIPIO_KEY",
    how="left"
)

# Second join: attach the number of gold-positive municipalities
block_map = block_map.merge(
    block_summary[["Block", "Gold_positive"]],
    on="Block",
    how="left"
)

# Check whether the joins worked
print("\nMAP DATA CHECK")
print("Total municipalities:", len(block_map))
print("Matched municipalities:", block_map["Block"].notna().sum())
print("Missing block assignments:", block_map["Block"].isna().sum())

# Create map
fig, ax = plt.subplots(figsize=(12, 10))

block_map.plot(
    column="Gold_positive",
    cmap="YlOrRd",
    legend=True,
    edgecolor="black",
    linewidth=0.15,
    missing_kwds={"color": "lightgrey"},
    ax=ax
)

ax.set_title(
    "Gold-Positive Municipalities per 100 km Spatial Block",
    fontsize=15,
    fontweight="bold",
    pad=20
)

ax.set_axis_off()

plt.tight_layout(rect=[0, 0, 1, 0.94])

plt.show()
