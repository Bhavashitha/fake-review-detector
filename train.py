import pandas as pd
import re
import string
import joblib

from sklearn.pipeline import Pipeline
from sklearn.model_selection import (
    train_test_split,
    GridSearchCV,
    StratifiedKFold
)

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load dataset
print("Loading dataset...")

df = pd.read_csv("data/deceptive-opinion.csv")

print("Dataset Shape:", df.shape)

# Keep only required columns
df = df[["deceptive", "text"]]

# Convert labels to numeric
df["deceptive"] = df["deceptive"].map({
    "truthful": 0,
    "deceptive": 1
})

# Text preprocessing
def clean_text(text):

    text = str(text).lower()

    text = re.sub(r"http\S+", "", text)

    text = re.sub(r"\d+", "", text)

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    text = re.sub(r"\s+", " ", text)

    return text.strip()

print("Cleaning reviews...")

df["text"] = df["text"].apply(clean_text)

X = df["text"]
y = df["deceptive"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Build ML pipeline
pipeline = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            stop_words="english"
        )
    ),
    (
        "svm",
        LinearSVC()
    )
])

# Hyperparameter search
param_grid = {

    "tfidf__max_features": [
        10000,
        20000,
        30000
    ],

    "tfidf__ngram_range": [
        (1, 1),
        (1, 2)
    ],

    "svm__C": [
        0.5,
        1,
        2,
        5
    ]
}

print("Running Grid Search...")

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

grid = GridSearchCV(
    estimator=pipeline,
    param_grid=param_grid,
    cv=cv,
    scoring="accuracy",
    n_jobs=-1,
    verbose=2
)

grid.fit(
    X_train,
    y_train
)

best_model = grid.best_estimator_

print("\nBest Parameters:")
print(grid.best_params_)

print("\nBest Cross Validation Accuracy:")
print(round(grid.best_score_ * 100, 2), "%")

# Evaluate on test set
predictions = best_model.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("\nTest Accuracy:")
print(round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions
    )
)

print("\nConfusion Matrix:")
print(
    confusion_matrix(
        y_test,
        predictions
    )
)

# Save model
joblib.dump(
    best_model,
    "models/fake_review_model.pkl"
)

print("\nModel saved successfully.")