"""Check the rendered reviews, including PDFs that have no matching TeX source."""
from pathlib import Path
import re
import sys
import pymupdf
from check_handout import BANNED, _AI_AGENCY_RX

RULES = BANNED + [
    (_AI_AGENCY_RX, 'abstraction agency'),
    (re.compile(r'\b(?:the question is the converse|keep in mind that|the key holds|'
                r'common wrong answers|wrong answers (?:come up|are common)|'
                r'the reason to ask is|a question that asks what)\b', re.I), 'staging'),
]

def check(path):
    hits = []
    with pymupdf.open(path) as doc:
        for page in doc:
            text = ' '.join(page.get_text(sort=True).split())
            if not text:
                hits.append((page.number+1, "missing text", ""))
            for rx, kind in RULES:
                for m in rx.finditer(text):
                    # "Project 4 - t² onto Span(...)" uses the mathematical verb.
                    if (m[0].lower().startswith('project ') and
                            re.match(r'\s*[+\-−]\s*\w.{0,25}?\bonto\b',text[m.end():])):
                        continue
                    hits.append((page.number+1, kind, m[0]))
        print(path, len(doc), "pages,", len(hits), "findings")
    for n, kind, match in hits:
        print(f'{path}:{n}  {kind}  {match}')
    return len(hits)

if __name__=='__main__':
    root = Path(sys.argv[1] if len(sys.argv)>1 else '.')/'semesters/2026-fall'
    paths = [root/course/'handouts/final-review/review.pdf' for course in ['cs61a','stat20']]
    paths.extend(root/course/'finals/final-review/handout.pdf' for course in ['math54','math110'])
    paths.append(root/'math54/handouts/2026-11-30-fourier-series/pilot.pdf')
    sys.exit(int(sum(map(check, paths))>0))
