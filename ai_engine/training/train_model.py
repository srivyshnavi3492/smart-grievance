"""Train the complaint text classifier from dataset/complaints.csv."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Sequence

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

AI_ENGINE_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET = AI_ENGINE_ROOT / "dataset" / "complaints.csv"
DEFAULT_MODEL = AI_ENGINE_ROOT / "models" / "complaint_classifier.joblib"


def load_training_data(dataset_path: Path) -> tuple[list[str], list[str]]:
    with dataset_path.open("r", encoding="utf-8-sig", newline="") as dataset_file:
        reader = csv.DictReader(dataset_file)
        required_columns = {"text", "category"}
        if reader.fieldnames is None or not required_columns.issubset(reader.fieldnames):
            raise ValueError("Dataset must contain 'text' and 'category' columns.")

        rows = [
            (row["text"].strip(), row["category"].strip())
            for row in reader
            if row.get("text") and row.get("category")
        ]

    if len(rows) < 2:
        raise ValueError("Dataset must contain at least two labeled complaints.")
    texts, labels = zip(*rows)
    if len(set(labels)) < 2:
        raise ValueError("Dataset must contain at least two distinct categories.")
    return list(texts), list(labels)


def train_model(dataset_path: Path = DEFAULT_DATASET, model_path: Path = DEFAULT_MODEL) -> Pipeline:
    texts, labels = load_training_data(dataset_path)
    classifier = Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
            ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced")),
        ]
    )
    classifier.fit(texts, labels)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(classifier, model_path)
    return classifier


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    parser.add_argument("--output", type=Path, default=DEFAULT_MODEL)
    args = parser.parse_args(argv)
    classifier = train_model(args.dataset, args.output)
    print(
        f"Trained classifier with {len(classifier.classes_)} categories; "
        f"saved to {args.output.resolve()}"
    )


if __name__ == "__main__":
    main()
