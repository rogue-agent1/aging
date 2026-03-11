#!/usr/bin/env python3
"""aging - Show aging of items by timestamp. Zero deps."""
import sys,time,datetime
def age(ts):
    d=time.time()-ts
    if d<60:return f'{d:.0f}s'
    if d<3600:return f'{d/60:.0f}m'
    if d<86400:return f'{d/3600:.1f}h'
    return f'{d/86400:.1f}d'
def main():
    now=time.time()
    for line in sys.stdin:
        parts=line.strip().split(None,1)
        if parts:
            try:
                ts=float(parts[0]);label=parts[1] if len(parts)>1 else ''
                print(f'{age(ts):>8s}  {label}')
            except:print(line.rstrip())
if __name__=='__main__':main()
