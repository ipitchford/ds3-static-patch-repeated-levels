# SPDX-License-Identifier: MIT
"""Compare a regenerated results/verify.txt with the shipped copy.

Policy (also stated in README.md, ENVIRONMENT.txt, REPLAY_RECEIPT.md and the CI workflow):
1. Byte-for-byte equality passes outright. This is what the macOS release replay gave.
2. Otherwise the files must have the same number of lines, and every line must be identical, except the two
   floating-point diagnostic lines, which start with "Totient sieve" and "Physical coupling". These are not
   certificates; verify.py itself tests each against its stated tolerance and exits 1 if one is exceeded.
3. In those two lines the tokens (separators: white space and = , : ; ( ) [ ] { } ' ") must match in number, every
   non-numeric token must be identical, and a number (a trailing "j" of a complex part is ignored) may differ only if
   (a) both values have absolute value at most 1e-8 (the printed quadrature discrepancies, which verify.py tests
   against 1e-12 and 1e-8), or (b) the two values differ by at most 1e-8 in absolute value. The totient-sieve partial
   sum must also stay inside the stated window -2.608 < partial < -2.607.
results/interpreter.txt records the interpreter of the archived run and is not compared. Exact rational and interval
certificate lines are compared exactly.
Usage: compare_outputs.py SHIPPED NEW. Exit 0 when the files agree, 1 otherwise. No assert (same behaviour under
python -O).
"""
import re
import sys

NUM = re.compile(r'^[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?j?$')
SEP = r"[\s=,:;()\[\]{}'\"]+"
FLOAT_LINES = ('Totient sieve', 'Physical coupling')


def tokens(line):
    return [t for t in re.split(SEP, line) if t]


def value(t):
    return float(t[:-1] if t.endswith('j') else t)


def main(argv):
    old_b, new_b = open(argv[1], 'rb').read(), open(argv[2], 'rb').read()
    if old_b == new_b:
        print(f'outputs match byte for byte: {argv[2]} equals {argv[1]}')
        return 0
    a, b = old_b.decode('utf-8').splitlines(), new_b.decode('utf-8').splitlines()
    if len(a) != len(b):
        print(f'COMPARISON FAILED: line counts differ ({len(a)} vs {len(b)})')
        return 1
    diffs = 0
    for n, (la, lb) in enumerate(zip(a, b), 1):
        if la == lb:
            continue
        if not la.startswith(FLOAT_LINES) or not lb.startswith(FLOAT_LINES):
            print(f'COMPARISON FAILED on line {n} (exact line): {la!r} vs {lb!r}')
            return 1
        ta, tb = tokens(la), tokens(lb)
        if len(ta) != len(tb):
            print(f'COMPARISON FAILED: token counts differ on line {n}')
            return 1
        for x, y in zip(ta, tb):
            if x == y:
                continue
            if NUM.match(x) and NUM.match(y):
                fx, fy = value(x), value(y)
                if (abs(fx) <= 1e-8 and abs(fy) <= 1e-8) or abs(fx - fy) <= 1e-8:
                    diffs += 1
                    print(f'  line {n}: {x} vs {y} (within the declared tolerance)')
                    continue
            print(f'COMPARISON FAILED on line {n}: {x!r} vs {y!r}')
            return 1
        if lb.startswith('Totient sieve'):
            m = re.search(r'partial (-?[0-9.]+)', lb)
            if not m or not (-2.608 < float(m.group(1)) < -2.607):
                print(f'COMPARISON FAILED on line {n}: totient-sieve value outside the stated window')
                return 1
    print(f'outputs match within the declared tolerance: {diffs} numeric differences in floating diagnostics; '
          'all other lines identical')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
