"""Grader shared by the CS 61A exercise page (run in Pyodide) and the build checks.

grade(code, extra) runs the code, then every doctest in it, then the extra
doctest text. It returns a dict with status pass / fail / error and details.
"""
import contextlib
import doctest
import io
import types
from collections.abc import Iterator
from dataclasses import dataclass, field


@dataclass
class Link:
    empty = ()
    first: object
    rest: object = ()
    __class_getitem__ = classmethod(types.GenericAlias)

    def __str__(self):
        items, s = [], self
        while s != ():
            items.append(str(s.first))
            s = s.rest
        return "(" + " ".join(items) + ")"


@dataclass
class Tree:
    label: object
    branches: list = field(default_factory=list)
    __class_getitem__ = classmethod(types.GenericAlias)

    def __post_init__(self):
        self.branches = list(self.branches)

    def is_leaf(self):
        return not self.branches

    def __str__(self):
        def lines(t, indent):
            yield "  " * indent + str(t.label)
            for b in t.branches:
                yield from lines(b, indent + 1)
        return "\n".join(lines(self, 0))


def is_leaf(t):
    return t.is_leaf()


PRELUDE = {"Link": Link, "Tree": Tree, "is_leaf": is_leaf, "Iterator": Iterator}
exec("type LinkedList[T] = Link | tuple[()]", PRELUDE)


def _run(test_text, globs, name):
    parser = doctest.DocTestParser()
    test = parser.get_doctest(test_text, globs, name, name, 0)
    out = io.StringIO()
    runner = doctest.DocTestRunner(optionflags=doctest.ELLIPSIS)
    runner.run(test, out=out.write, clear_globs=False)
    return runner.failures, out.getvalue()


def _first_failure(report):
    blocks = [b.strip() for b in report.split("*" * 70) if b.strip()]
    return blocks[0] if blocks else report.strip()


def grade(code, extra=""):
    stdout = io.StringIO()
    module = types.ModuleType("exercise")
    module.__dict__.update(PRELUDE)
    try:
        with contextlib.redirect_stdout(stdout):
            exec(compile(code, "<exercise>", "exec"), module.__dict__)
    except Exception as exc:
        return {"status": "error", "detail": f"{type(exc).__name__}: {exc}", "stdout": stdout.getvalue()}
    finder = doctest.DocTestFinder(recurse=True)
    texts = []
    for obj in module.__dict__.values():
        if isinstance(obj, (types.FunctionType, type)) and getattr(obj, "__module__", None) == "exercise":
            for t in finder.find(obj, obj.__name__, globs={}):
                if t.examples:
                    texts.append((t.name, t.docstring or ""))
    if extra:
        texts.append(("more cases", extra))
    globs = dict(module.__dict__)
    for name, text in texts:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                failures, report = _run(text, globs, name)
        except Exception as exc:
            return {"status": "error", "detail": f"{type(exc).__name__}: {exc}", "stdout": stdout.getvalue()}
        if failures:
            detail = _first_failure(report)
            detail = detail.replace('File "' + name + '", line ', "line ")
            return {"status": "fail", "detail": detail, "stdout": stdout.getvalue()}
    return {"status": "pass", "detail": "All examples and extra cases passed.", "stdout": stdout.getvalue()}
