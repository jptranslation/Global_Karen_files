"""Shared helpers: load the Karen Bible lined up with the KJV, and split Karen into syllables."""
import re, os
G = r"C:\AI_Files\EGW_AI_Books\Global_Karen_files"
BASE = "\u1000-\u1021\u1025-\u1027\u1029\u1061\u1065\u1066\u106e-\u1070"
MARK = "\u102b-\u103e\u1062-\u1064\u1067-\u106d\u1071-\u1074\u105e-\u1060"
TOK = re.compile(rf"[{BASE}][{MARK}]*|[\u1040-\u1049]+|[^\s\u200b]")
SYL = re.compile(rf"^[{BASE}]")

def syl(t):
    """Text -> list of syllables and punctuation marks (zero-width spaces ignored)."""
    return TOK.findall(t.replace("\u200b", ""))

def load():
    """-> list of (reference, Karen, KJV)"""
    K = open(G + r"\Karen_Bible\Sgaw_Karen_Bible_indexed.txt", encoding="utf-8").read().splitlines()
    K = [l.split("\t", 1) for l in K if "\t" in l]
    E = open(G + r"\kjv.txt", encoding="cp1252", errors="replace").read().splitlines()
    out = []
    for (r, k), e in zip(K, E):
        k = re.sub(r"\[(Title|Note):[^\]]*\]", "", k).replace("\u200b", "")
        e = re.sub(r"<[^>]*>", "", e)
        out.append((r, k.strip(), e.strip()))
    return out
