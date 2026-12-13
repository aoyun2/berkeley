"""Assemble the two cumulative math reviews. Keep the TeX outputs independent."""
from pathlib import Path
import pymupdf as pdf

def assemble(folder, destination):
    folder = Path(folder)
    with pdf.open(folder / "final-review/handout.pdf") as review:
        toc = review.get_toc()
        targets = review.resolve_names()
        initial = len(review)
        total = initial
        def add(path, title, level=1, sections=False):
            nonlocal total
            with pdf.open(folder / path) as part:
                toc.append([level, title, len(review)+1])
                if sections:
                    for depth, name, page in part.get_toc():
                        if depth==1:
                            toc.append([level+1, name, len(review)+page])
                total += len(part)
                review.insert_pdf(part)
        add("practice-final/exam.pdf", "Practice final")
        for i in range(1,5):
            add(f"mock-final-{i}/exam.pdf", f"Mock final {i}")
        add("cheat-sheet-guide/handout.pdf","Formula sheet")
        toc.append([1,"Solutions",len(review)+1])
        add("final-review/drills-solutions.pdf",
            "D1–D20 and T1–T35" if folder.parent.name=="math54" else "D1–D20",2)
        add("final-review/solutions.pdf","Practice final and review questions",2,True)
        for i in range(1,5):
            add(f"mock-final-{i}/solutions.pdf", f"Mock final {i}",2)
        review.set_toc(toc,collapse=2)
        assert len(review)==total and set(targets)<=set(review.resolve_names())
        review.save(destination,garbage=3,deflate=True)
    print(folder.parent.name, initial, "review pages,",total,"pages including exams and solutions")
