import csv,json,random,statistics
from pathlib import Path
P=Path(__file__).parent
F={r['id']:r for r in csv.DictReader(open(P/'factors.csv'))}
R=list(csv.DictReader(open(P/'inventory.csv')))
K=['climate','acidification','water']
def calculate(s,grid=.05,hours=90000,eta=None,mult=None):
    out={}; mult=mult or {}
    for r in R:
        q=float(r[s]); f=F[r['factor']]; stage=r['stage']
        if r['factor']=='use_electricity': q=2*hours/((eta or (.60 if s=='baseline' else .72))*(.90 if s=='baseline' else .92))
        vals=[q*(grid if r['factor']=='use_electricity' and k=='climate' else float(f[k]))*mult.get(r['factor'],1) for k in K]
        a=out.setdefault(stage,[0,0,0]); out[stage]=[x+y for x,y in zip(a,vals)]
    return {'stages':out,'totals':[sum(v[i] for v in out.values()) for i in range(3)]}
def quantile(a,p):
    a=sorted(a); return a[round((len(a)-1)*p)]
def main():
    b=calculate('baseline'); e=calculate('eco'); rng=random.Random(42); reductions=[]
    for _ in range(5000):
        grid=rng.triangular(.02,.20,.05); hours=rng.triangular(60000,100000,90000); mult={k:rng.triangular(.8,1.2,1) for k in F if k!='use_electricity'}
        x=calculate('baseline',grid,hours,rng.triangular(.56,.64,.60),mult)['totals'][0]; y=calculate('eco',grid,hours,rng.triangular(.65,.76,.72),mult)['totals'][0]; reductions.append(100*(1-y/x))
    m={'baseline':b,'eco':e,'reduction_pct':[100*(1-y/x) for x,y in zip(b['totals'],e['totals'])],'uncertainty':{'runs':len(reductions),'p05':quantile(reductions,.05),'median':statistics.median(reductions),'p95':quantile(reductions,.95),'fraction_positive':sum(x>0 for x in reductions)/len(reductions)},'sensitivity':[{'grid':g,'baseline':calculate('baseline',g)['totals'][0],'eco':calculate('eco',g)['totals'][0]} for g in [.02,.05,.1,.2,.4]]}
    (P/'metrics.json').write_text(json.dumps(m,indent=2)); print(json.dumps(m,indent=2))
if __name__=='__main__':main()
