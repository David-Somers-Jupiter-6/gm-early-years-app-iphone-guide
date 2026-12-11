"""Build presentation mock-up 5.40: the 5.39 presentation with rewritten words.

Same design as 5.39 (scripts/present539/template.html); words in scripts/present539/words-5.40.js:
shorter sentences, plain English, says why only the account holder can sign in,
a real-life question ("A partner wants to sign in...") and "Are you the account holder?".

Usage:  python3 scripts/make540.py
Writes: preview/mockup-5.40.html and releases/GM_Early_Years_App_iPhone_v5.40.html
"""
from make539 import build

build('5.40')
