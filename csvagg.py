#!/usr/bin/env python3
"""csvagg - Aggregate CSV columns. Zero deps."""
import sys,csv,statistics
def main():
    if len(sys.argv)<3:print('Usage: csvagg.py <col> <sum|avg|min|max|count> [file]');sys.exit(1)
    col,op=sys.argv[1],sys.argv[2]
    src=open(sys.argv[3]) if len(sys.argv)>3 else sys.stdin
    vals=[float(r[col]) for r in csv.DictReader(src) if r.get(col)]
    ops={'sum':sum(vals),'avg':statistics.mean(vals),'min':min(vals),'max':max(vals),'count':len(vals),'median':statistics.median(vals)}
    print(f'{op}({col}) = {ops.get(op,"unknown")}')
if __name__=='__main__':main()
