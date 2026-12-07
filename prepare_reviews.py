"""Convert the Olist review CSV into traceable, minimally cleaned JSONL."""
import argparse
import csv
import hashlib
import json
import re
import unicodedata
from pathlib import Path

EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[a-z]{2,}", re.IGNORECASE)
PHONE = re.compile(r"(?<!\d)(?:\+55[ .-]?)?(?:\(\d{2}\)|\d{2})[ .-]?\d{4,5}[- ]?\d{4}(?!\d)")


def clean(value):
    value = unicodedata.normalize('NFC', value or '')
    value = EMAIL.sub('[e-mail ocultado]', value)
    value = PHONE.sub('[telefone ocultado]', value)
    return ' '.join(value.split())


def prepare(source, target):
    required = {'review_id', 'order_id', 'review_score', 'review_comment_message', 'review_creation_date'}
    count = 0
    seen = set()
    with source.open(encoding='utf-8-sig', newline='') as stream:
        rows = csv.DictReader(stream)
        if not required.issubset(rows.fieldnames or []):
            raise ValueError('Esperado o CSV olist_order_reviews_dataset.csv da Olist.')
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('x', encoding='utf-8') as output:
            for row in rows:
                body = clean(row['review_comment_message'])
                if not body or not row['review_id'] or not row['order_id']:
                    continue
                score = int(row['review_score'])
                if score not in range(1, 6):
                    raise ValueError(f'Nota inválida na linha {rows.line_num}.')
                title = clean(row.get('review_comment_title'))
                date = row['review_creation_date'][:10]
                key = [row['review_id'], row['order_id'], str(score), date, title, body]
                digest = hashlib.sha256(json.dumps(key, ensure_ascii=False).encode()).hexdigest()
                if digest in seen:
                    continue
                seen.add(digest)
                document = dict(id=digest, score=score, review_date=date, title=title, text=body)
                output.write(json.dumps(document, ensure_ascii=False) + '\n')
                count += 1
    return count


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('jsonl', type=Path)
    args = parser.parse_args()
    print(f'{prepare(args.csv, args.jsonl)} avaliações preparadas.')
