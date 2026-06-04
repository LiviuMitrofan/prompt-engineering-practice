"""
05 — Eval.

TODO:
  1. Load evals/golden_set.json.
  2. Build a classification prompt (system + human turn).
  3. For each case, predict a label and compare to the expected value.
  4. Print a PASS/FAIL row per case and a final accuracy score.
"""
import json
import pathlib
from langchain_core.prompts import ChatPromptTemplate
from llm import get_chat_model, banner


GOLDEN = pathlib.Path(__file__).parent / "evals" / "golden_set.json"


def main():
    model = get_chat_model()
    cases = json.loads(GOLDEN.read_text())

    # TODO: define classification prompt
    # TODO: loop over cases, predict, compare
    # TODO: print results and accuracy score


if __name__ == "__main__":
    main()
