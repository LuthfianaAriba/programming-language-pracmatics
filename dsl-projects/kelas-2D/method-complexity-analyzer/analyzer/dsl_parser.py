"""Lark: teks DSL -> parse tree DSL (parser LALR)."""
import os
from lark import Lark

_GRAMMAR = os.path.join(os.path.dirname(__file__), "..", "grammar.lark")
_parser = Lark.open(_GRAMMAR, parser="lalr")


def read_rules(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_dsl(dsl_code):
    return _parser.parse(dsl_code)
