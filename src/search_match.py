#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""
Shared search matching for history and bookmarks.

Standard library only (no installation required), Python 3.7+.

Query syntax:
    car travel      words combined with the default operator (AND/OR setting)
    car&travel      all terms must match
    car|travel      any term may match

Results are ranked by match quality: entries matching all terms first,
title hits above URL/folder hits, whole words above prefixes above
substrings above fuzzy (typo tolerant) matches.
"""
import re
from difflib import SequenceMatcher
from typing import Dict, List, Sequence, Set, Tuple
from unicodedata import normalize

# Minimum term length for fuzzy matching (short terms produce too much noise)
FUZZY_MIN_LEN = 5
# Minimum similarity ratio (0..1) for a fuzzy word match
FUZZY_MIN_RATIO = 0.85

SCORE_WORD = 1.0
SCORE_PREFIX = 0.9
SCORE_SUBSTRING = 0.75
SCORE_FUZZY = 0.5

# Bonus ensures entries matching every term rank above partial matches
ALL_TERMS_BONUS = 1000.0

_WORD_RE = re.compile(r"\w+", re.UNICODE)


def _norm(text) -> str:
    return normalize("NFC", str(text)).lower() if text else ""


def parse_query(query: str, default_and: bool = True) -> Tuple[List[str], bool]:
    """
    Split a query into normalized terms and determine the logic.

    Args:
        query (str): raw query
        default_and (bool): logic for whitespace separated words

    Returns:
        tuple: (terms, use_and)
    """
    query = query or ""
    if "&" in query:
        parts, use_and = query.split("&"), True
    elif "|" in query:
        parts, use_and = query.split("|"), False
    else:
        parts, use_and = query.split(), default_and
    terms = [_norm(p).strip() for p in parts]
    return [t for t in terms if t], use_and


def _fuzzy_words(term: str, vocab: Set[str]) -> Dict[str, float]:
    """Return vocabulary words similar to term, mapped to their ratio."""
    if len(term) < FUZZY_MIN_LEN or " " in term:
        return {}
    tlen = len(term)
    sm = SequenceMatcher(None, "", term)  # seq2 cached for speed
    found = {}
    for w in vocab:
        if abs(len(w) - tlen) > 2 or w == term:
            continue
        sm.set_seq1(w)
        if sm.real_quick_ratio() < FUZZY_MIN_RATIO or sm.quick_ratio() < FUZZY_MIN_RATIO:
            continue
        r = sm.ratio()
        if r >= FUZZY_MIN_RATIO:
            found[w] = r
    return found


def _score_field(term: str, text: str, words: Sequence[str], fuzzy: Dict[str, float]) -> float:
    """Score a single term against a single (normalized) field."""
    if not text:
        return 0.0
    if term in text:
        best = SCORE_SUBSTRING
        for w in words:
            if w == term:
                return SCORE_WORD
            if w.startswith(term):
                best = SCORE_PREFIX
        return best
    if fuzzy:
        best = 0.0
        for w in words:
            r = fuzzy.get(w)
            if r and r > best:
                best = r
        return SCORE_FUZZY * best
    return 0.0


def rank(items: list, query: str, fields: Sequence[Tuple[int, float]],
         default_and: bool = True) -> list:
    """
    Filter and rank items by how well they match the query.

    Args:
        items (list): list of tuples
        query (str): search query
        fields (list): (tuple index, weight) pairs to search in
        default_and (bool): True = AND, False = OR for space separated words

    Returns:
        list: matching items, best match first. Ties keep the input order.
    """
    terms, use_and = parse_query(query, default_and)
    if not terms:
        return list(items)

    # Normalize and tokenize searchable fields once per item
    prepared = []
    vocab = set()
    need_vocab = any(len(t) >= FUZZY_MIN_LEN for t in terms)
    for it in items:
        texts = [(_norm(it[i]), w) for i, w in fields]
        toks = [_WORD_RE.findall(t) for t, _ in texts]
        if need_vocab:
            for tk in toks:
                vocab.update(tk)
        prepared.append((it, texts, toks))

    fuzzy_maps = [_fuzzy_words(t, vocab) if need_vocab else {} for t in terms]

    scored = []
    n_terms = len(terms)
    for pos, (it, texts, toks) in enumerate(prepared):
        total = 0.0
        matched = 0
        for term, fz in zip(terms, fuzzy_maps):
            best = 0.0
            for (text, weight), words in zip(texts, toks):
                s = _score_field(term, text, words, fz) * weight
                if s > best:
                    best = s
            if best > 0:
                matched += 1
                total += best
            elif use_and:
                break
        if matched == 0 or (use_and and matched < n_terms):
            continue
        if matched == n_terms:
            total += ALL_TERMS_BONUS
        scored.append((-total, pos, it))

    scored.sort()
    return [it for _, _, it in scored]
