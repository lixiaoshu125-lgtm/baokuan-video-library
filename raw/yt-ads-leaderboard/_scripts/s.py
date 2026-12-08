import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reslib import *
for q in sys.argv[1:]:
    print(q)
    for e in search(q,6): print("  ",e["id"],e["title"],"|",e.get("channel"))
