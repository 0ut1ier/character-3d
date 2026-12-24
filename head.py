"""Closed, bounded geometry filter. No file paths, plugins, eval or subprocesses."""
import json
import math
import sys

def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError()
    return obj

def check(raw):
    if len(raw) > 4096 or not raw.isascii():
        raise ValueError()
    d = json.loads(raw.decode('ascii'), object_pairs_hook=unique)
    if type(d) is not dict or set(d) != {'sections', 'hinge', 'ear', 'band'}:
        raise ValueError()
    def vector(row, bounds):
        if type(row) is not list or len(row) != len(bounds):
            raise ValueError()
        for x, (lo, hi) in zip(row, bounds):
            if type(x) not in (int, float) or not math.isfinite(x) or not lo <= x <= hi:
                raise ValueError()
    s = d['sections']
    if type(s) is not list or not 5 <= len(s) <= 32:
        raise ValueError()
    for row in s:
        vector(row, [(0,200),(0.1,100),(0.1,100),(-70,70)])
    if any(b[0]-a[0] < .25 for a,b in zip(s,s[1:])):
        raise ValueError()
    vector(d['hinge'], [(40,51),(60,77),(98,112)])
    vector(d['ear'], [(49,62),(-2,15),(98,115)])
    vector(d['band'], [(40,57),(-46,-24),(125,144)])
    return d

if __name__ == '__main__':
    if len(sys.argv)!=1 or not sys.flags.isolated or not sys.flags.no_site:
        sys.exit('Requires -I -S, stdin only')
    try:
        print(json.dumps(check(sys.stdin.buffer.read(4097)),allow_nan=False,separators=(',',':')))
    except (ValueError, RecursionError, OverflowError):
        sys.exit('Rejected numeric input')
