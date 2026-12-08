from recur import query,OPS
for name,(power,f) in OPS.items():
 for n in range(101):assert query(name,n)['value']==sum(i**power for i in range(1,n+1))
assert query('unknown',1)['status']=='abstain'
assert query('sum_squares',-1)['status']=='abstain'
print('305 checks passed')
