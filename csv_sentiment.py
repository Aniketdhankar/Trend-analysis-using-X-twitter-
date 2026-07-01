import csv
from collections.abc import Callable, Iterable
from typing import Any, TypedDict


TEXT_COLUMN_CANDIDATES = ("tweet", "text", "full_text", "content", "body", "message")


class SentimentRow(TypedDict):
    sentiment: str
    tweet: str


def find_text_column(fieldnames: Iterable[str]) -> str:
    normalized = {field.strip().lower(): field for field in fieldnames if field}
    for candidate in TEXT_COLUMN_CANDIDATES:
        if candidate in normalized:
            return normalized[candidate]
    available = ", ".join(sorted(normalized.values()))
    raise ValueError(f"CSV must include one text column. Available columns: {available}")


def read_tweet_texts(csv_file: Any) -> list[str]:
    text = csv_file.read().decode("utf-8-sig")
    reader = csv.DictReader(text.splitlines())
    if reader.fieldnames is None:
        raise ValueError("CSV must include a header row.")
    text_column = find_text_column(reader.fieldnames)
    tweets = []
    for row in reader:
        value = row.get(text_column)
        if value is not None and value.strip():
            tweets.append(value.strip())
    if not tweets:
        raise ValueError("CSV did not contain any non-empty tweet text.")
    return tweets


def classify_texts(
    texts: Iterable[str],
    analyzer: Callable[[str], list[dict[str, Any]]],
) -> list[SentimentRow]:
    rows: list[SentimentRow] = []
    for text in texts:
        sentiment = analyzer(text)[0]
        label = str(sentiment.get("label", "neutral")).lower()
        if "positive" in label:
            normalized_label = "positive"
        elif "negative" in label:
            normalized_label = "negative"
        else:
            normalized_label = "neutral"
        rows.append({"sentiment": normalized_label, "tweet": text})
    return rows


def summarize_rows(rows: Iterable[SentimentRow]) -> dict[str, int]:
    summary = {"positive": 0, "negative": 0, "neutral": 0}
    for row in rows:
        summary[row["sentiment"]] += 1
    return summary


def write_sentiment_rows(path: str, rows: Iterable[SentimentRow]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as output_file:
        writer = csv.writer(output_file)
        writer.writerow(["sentiment", "tweet"])
        for row in rows:
            writer.writerow([row["sentiment"], row["tweet"]])
