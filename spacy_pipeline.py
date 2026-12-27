import argparse
from pathlib import Path

import pandas as pd
import spacy
from spacy import displacy


DEFAULT_TEXT = (
    "Apple Inc. was founded by Steve Jobs, Steve Wozniak, and Ronald Wayne on April 1, 1976, in California. "
    "Its first product was the Apple I computer."
)


def token_table(doc) -> pd.DataFrame:
    return pd.DataFrame([
        {
            "token":   token.text,
            "lemma":   token.lemma_,
            "pos":     token.pos_,
            "tag":     token.tag_,
            "dep":     token.dep_,
            "head":    token.head.text,
            "is_stop": token.is_stop,
        }
        for token in doc
    ])


def entity_table(doc) -> pd.DataFrame:
    return pd.DataFrame([
        {"entity": ent.text, "label": ent.label_, "meaning": spacy.explain(ent.label_), "start": ent.start_char}
        for ent in doc.ents
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text", nargs="?", default=DEFAULT_TEXT)
    ap.add_argument("--model", "-m", default="en_core_web_sm")
    ap.add_argument("--output", "-o", default="output")
    args = ap.parse_args()

    nlp = spacy.load(args.model)
    doc = nlp(args.text)

    print("=" * 60)
    print(f"  spaCy {args.model} — pipeline: {', '.join(nlp.pipe_names)}")
    print("=" * 60)

    print("\nSentences:")
    for index, sentence in enumerate(doc.sents, 1):
        print(f"  {index}. {sentence.text}")

    print("\nTokens:")
    print(token_table(doc).to_string(index=False))

    print("\nNamed entities:")
    entities = entity_table(doc)
    print(entities.to_string(index=False) if not entities.empty else "  none")

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    token_table(doc).to_csv(output_dir / "tokens.csv", index=False)
    entities.to_csv(output_dir / "entities.csv", index=False)
    (output_dir / "entities.html").write_text(displacy.render(doc, style="ent", page=True), encoding="utf-8")
    (output_dir / "dependencies.html").write_text(
        displacy.render(list(doc.sents), style="dep", page=True), encoding="utf-8"
    )

    print("\n" + "=" * 60)
    print(f"Saved : {output_dir}/tokens.csv, entities.csv, entities.html, dependencies.html")


if __name__ == "__main__":
    main()
