"""
05 — Evaluate prompts like code.

A prompt change is a code change: it can regress. So keep a small labelled
"golden set" and score every prompt version against it. This is the difference
between shipping on vibes and shipping with confidence.

Run:  python 05_eval.py         (uses your configured model)
      python 05_eval.py --demo  (stubbed, always predicts 'other')
"""
import json
import pathlib
from langchain_core.prompts import ChatPromptTemplate
from llm import get_chat_model, banner

GOLDEN = pathlib.Path(__file__).parent / "evals" / "golden_set.json"

# The prompt under test. Bump the version + tweak wording, re-run, compare scores.
PROMPT_VERSION = "v2"
classify = ChatPromptTemplate.from_messages([
    ("system",
     "Classify the support message into exactly one label: billing, bug, "
     "feature, or other. 'billing' covers charges, invoices, refunds, VAT. "
     "Reply with only the lowercase label."),
    ("human", "{input}"),
])


def predict(model, text: str) -> str:
    raw = (classify | model).invoke({"input": text}).content
    return raw.strip().lower().split()[0] if raw.strip() else ""


def main():
    cases = json.loads(GOLDEN.read_text())
    model = get_chat_model()

    correct, rows = 0, []
    for c in cases:
        pred = predict(model, c["input"])
        ok = pred == c["expected"]
        correct += ok
        rows.append((ok, c["expected"], pred, c["input"]))

    banner(f"Eval results for prompt {PROMPT_VERSION}")
    for ok, exp, pred, text in rows:
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] expected={exp:<8} got={pred:<8} | {text[:45]}")

    score = correct / len(cases)
    print(f"\nAccuracy: {correct}/{len(cases)} = {score:.0%}")

    # In CI you'd assert a floor so a bad prompt edit fails the build:
    THRESHOLD = 0.75
    if "--demo" not in __import__("sys").argv:
        assert score >= THRESHOLD, f"Regression! {score:.0%} < {THRESHOLD:.0%}"


if __name__ == "__main__":
    main()
