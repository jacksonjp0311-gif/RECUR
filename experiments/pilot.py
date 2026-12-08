"""Isolated arithmetic experiment. No agent tools, networking or policy integration."""
import json, random, time, pathlib, statistics
from math import prod
P=pathlib.Path(__file__).parent
# Identity: sum_{k=1}^n k^2 = n(n+1)(2n+1)/6.
def direct(n): return sum(k*k for k in range(1,n+1))
def formula(n): return n*(n+1)*(2*n+1)//6
assert all(direct(n)==formula(n) for n in range(101))
record={'schema':1,'domain':'sum-of-squares','formula':'n*(n+1)*(2*n+1)//6','scope':'nonnegative integers','status':'experimental','checks':101}
(P/'candidate.json').write_text(json.dumps(record,indent=2))
r=random.Random(731); queries=r.sample(range(1000,10000),100)*2; r.shuffle(queries)
def run(kind):
 cache={}; start=time.perf_counter_ns(); out=[]
 for n in queries:
  if kind=='cold': v=direct(n)
  elif kind=='cache':
   if n not in cache: cache[n]=direct(n)
   v=cache[n]
  else: v=formula(n)
  out.append(v)
 return time.perf_counter_ns()-start,out
measure={k:[] for k in ('cold','cache','formula')}; expected=[direct(n) for n in queries]
for _ in range(5):
 order=list(measure);r.shuffle(order)
 for k in order:
  t,out=run(k);assert out==expected;measure[k].append(t/1e6)
report={'queries':len(queries),'distinct':len(set(queries)),'correct_each':len(queries),'median_ms':{k:statistics.median(v) for k,v in measure.items()},'scope':'synthetic CPU arithmetic only; no model tokens measured; candidate supplied, not discovered; persistence overhead excluded from timing'}
(P/'results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
