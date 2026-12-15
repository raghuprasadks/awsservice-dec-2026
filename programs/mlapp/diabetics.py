"""Train a simple classifier on the publicly available Pima Indians dataset."""

import argparse
import csv
import io
from pathlib import Path
from urllib.request import urlopen

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import StandardScaler


DATA_URL = (
    "https://raw.githubusercontent.com/jbrownlee/Datasets/master/"
    "pima-indians-diabetes.data.csv"
)


def load_dataset(source: str) -> tuple[list[list[float]], list[int]]:
    """Load the headerless Pima Indians diabetes CSV from a URL or local file."""
    if source.startswith(("http://", "https://")):
        stream = io.TextIOWrapper(
            urlopen(source, timeout=30), encoding="utf-8", newline=""
        )
    else:
        stream = Path(source).open("r", encoding="utf-8-sig", newline="")

    features: list[list[float]] = []
    labels: list[int] = []
    with stream:
        for line_number, row in enumerate(csv.reader(stream), start=1):
            if len(row) != 9:
                raise ValueError(
                    f"Expected 9 columns on CSV line {line_number}, got {len(row)}."
                )
            try:
                values = [float(value) for value in row]
            except ValueError as exc:
                raise ValueError(f"Non-numeric value on CSV line {line_number}.") from exc
            if values[-1] not in (0, 1):
                raise ValueError(f"Outcome must be 0 or 1 on CSV line {line_number}.")
            features.append(values[:-1])
            labels.append(int(values[-1]))

    if not features:
        raise ValueError("The dataset is empty.")
    if len(set(labels)) < 2:
        raise ValueError("The dataset must contain both outcome classes (0 and 1).")
    return features, labels


def create_model() -> Pipeline:
    """Create the classifier pipeline used by both the script and API."""
    return make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000, random_state=42),
    )


def train_model(source: str = DATA_URL) -> Pipeline:
    """Train the classifier on the full dataset and return the fitted model."""
    features, labels = load_dataset(source)
    model = create_model()
    model.fit(features, labels)
    return model


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Classify diabetes outcome using the Pima Indians dataset."
    )
    parser.add_argument(
        "--data",
        default=DATA_URL,
        help="CSV file path or URL (default: public Pima Indians dataset)",
    )
    args = parser.parse_args()

    features, labels = load_dataset(args.data)
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=0.2,
        random_state=42,
        stratify=labels,
    )

    model = create_model()
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    print(f"Dataset rows: {len(features)}")
    print(f"Test accuracy: {accuracy_score(y_test, predictions):.3f}")
    print("Confusion matrix (rows: actual, columns: predicted; classes: 0, 1):")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))
    print("Classification report:")
    print(
        classification_report(
            y_test,
            predictions,
            labels=[0, 1],
            target_names=["No diabetes", "Diabetes"],
            zero_division=0,
        )
    )
    print("Educational example only; this model is not a medical diagnostic tool.")


if __name__ == "__main__":
    main()
