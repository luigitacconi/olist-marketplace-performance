import pandas as pd
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request
import sys
import json


FOLDER = Path(__file__).parent
ENDPOINT = "https://openrouter.ai/api/alpha/decisions"
# paste your OpenRouter API key here
API_KEY = ""


def load_late_low_reviews():
    sys.path.append(str(Path(__file__).parent.parent / "Pandas_Analysis"))
    from convert_dates import convert_dates
    from experience_analysis import one_review_per_order
    from files import load
    from service_analysis import add_delay, evaluable_deliveries

    orders = convert_dates(load("olist_orders_dataset.csv"))
    reviews = convert_dates(load("olist_order_reviews_dataset.csv"))
    orders["month"] = orders["order_purchase_timestamp"].dt.strftime("%Y-%m")

    deliveries = add_delay(evaluable_deliveries(orders))
    unique_reviews = one_review_per_order(reviews)

    table = deliveries.merge(unique_reviews, on="order_id", how="inner")
    late_low = table[(table["late"]) & (table["review_score"] <= 2)]
    late_low["text"] = late_low["review_comment_message"].fillna(
        "").str.strip()
    late_low = late_low[late_low["text"] != ""]
    late_low["before_delivery"] = (
        late_low["review_answer_timestamp"] < late_low["order_delivered_customer_date"]
    )
    return late_low


def ask_jev(schema, text):
    payload = {
        "model": schema["model"],
        "state": {
            "instructions": schema["instructions"],
            "examples": schema["examples"],
            "review_text": text,
        },
        "questions": schema["questions"],
    }
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {API_KEY}",
                 "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        data = json.loads(response.read().decode("utf-8"))

    answer = data["answers"]["complaint_reason"]
    cost = data["usage"]["cost"]
    return answer["choice"], answer["confidence"], cost


def main():
    schema = json.loads(
        (FOLDER / "jev_analysis.json").read_text(encoding="utf-8"))
    reviews = load_late_low_reviews()

    def process(row):
        try:
            reason, confidence, cost = ask_jev(schema, row["text"])
            error = ""
        except Exception as err:
            reason, confidence, cost = None, None, 0.0
            error = type(err).__name__

        return {
            "order_id": row["order_id"],
            "review_id": row["review_id"],
            "review_text": row["text"],
            "review_score": row["review_score"],
            "before_delivery": row["before_delivery"],
            "complaint_reason": reason,
            "confidence": confidence,
            "cost_usd": cost,
            "error": error,
        }

    rows = [row for _, row in reviews.iterrows()]
    print(f"Running {len(rows)} reviews...")
    with ThreadPoolExecutor(max_workers=15) as pool:
        results = list(pool.map(process, rows))

    df = pd.DataFrame(results)
    df.to_csv(FOLDER / "jev_results.csv", index=False)
    print(
        f"total cost: ${df['cost_usd'].sum():.5f} | errors: {(df['error'] != '').sum()}")
    print(df["complaint_reason"].value_counts())


if __name__ == "__main__":
    main()
