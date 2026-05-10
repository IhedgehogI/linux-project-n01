from __future__ import annotations

from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup
from flask import Flask, jsonify, render_template

APP_DIR = Path(__file__).resolve().parent
DATA_FILE = APP_DIR / "data" / "source.html"

STUDENT = {
    "name": "Semen Karpitsky",
    "team": "Linux Lab Batch",
    "lab_id": "Project-01",
}

app = Flask(__name__)


def load_quotes() -> list[dict[str, str]]:
    soup = BeautifulSoup(DATA_FILE.read_text(encoding="utf-8"), "html.parser")
    quotes: list[dict[str, str]] = []
    for card in soup.select(".quote-card"):
        quotes.append(
            {
                "title": card.select_one(".quote-title").get_text(strip=True),
                "author": card.select_one(".quote-author").get_text(strip=True),
                "value": card["data-score"],
            }
        )
    return quotes


def build_chart_rows(quotes: list[dict[str, str]]) -> list[dict[str, str | int]]:
    counts = Counter(item["author"] for item in quotes)
    max_count = max(counts.values(), default=1)
    rows = []
    for author, count in counts.items():
        rows.append(
            {
                "author": author,
                "count": count,
                "width": int((count / max_count) * 100),
            }
        )
    return sorted(rows, key=lambda item: (-int(item["count"]), str(item["author"])))


@app.get("/")
def index():
    quotes = load_quotes()
    chart_rows = build_chart_rows(quotes)
    return render_template(
        "index.html",
        student=STUDENT,
        quotes=quotes,
        chart_rows=chart_rows,
    )


@app.get("/health")
def health():
    return jsonify(
        {
            "app": "flask-dashboard",
            "lab": "Project-01",
            "status": "ok",
            "quotes": len(load_quotes()),
        }
    )


@app.get("/api/student")
def student():
    return jsonify(STUDENT)

