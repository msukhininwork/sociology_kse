# PISA 2025: SES inequality metrics with standard errors for Ukraine, Poland, Estonia, Romania.
# Sampling variance: 80 Fay BRR replicate weights (k = 0.5): V = 1/(80*(1-0.5)^2) * sum (theta_r - theta)^2 = sum/20.
# Measurement variance: 10 plausible values combined with Rubin's rules: total = mean(V_pv) + (1 + 1/10) * var(theta_pv).
import pandas as pd, numpy as np, json, os, sys
d=pd.read_pickle(os.path.expanduser('~/work/four.pkl'))
NAMES={'QUA':'Ukraine','POL':'Poland','EST':'Estonia','ROU':'Romania'}
RW=['W_FSTUWT']+[f'W_FSTURWT{i}' for i in range(1,81)]

def wq(x,w,q):
    o=np.argsort(x); x=x[o]; c=np.cumsum(w[o]); return x[np.searchsorted(c,q*c[-1])]

def metrics(g,y,w,quart):
    m={}
    m['mean']=np.average(y,weights=w)
    e=g.ESCS.values; ok=~np.isnan(e)
    X=np.column_stack([np.ones(ok.sum()),e[ok]]); sw=np.sqrt(w[ok])
    b=np.linalg.lstsq(X*sw[:,None],y[ok]*sw,rcond=None)[0]
    res=y[ok]-X@b; yb=np.average(y[ok],weights=w[ok])
    m['escs_slope']=b[1]; m['escs_r2']=100*(1-np.sum(w[ok]*res**2)/np.sum(w[ok]*(y[ok]-yb)**2))
    for q in range(1,5):
        s=quart==q; m[f'q{q}']=np.average(y[s],weights=w[s])
    m['gap']=m['q4']-m['q1']
    top=y>=wq(y,w,0.75); s=quart==1
    m['resilient']=100*np.average(top[s],weights=w[s])
    sid=g.CNTSCHID.values
    df=pd.DataFrame({'s':sid,'w':w,'y':y,'wy':w*y,'e':np.where(ok,e,0),'we':np.where(ok,w,0)})
    gs=df.groupby('s').agg(W=('w','sum'),WY=('wy','sum'),WE=('we','sum'))
    df2=pd.DataFrame({'s':sid,'e':np.where(ok,e,0)*np.where(ok,w,0)}).groupby('s').e.sum()
    gs['ym']=gs.WY/gs.W; gs['em']=df2/gs.WE.replace(0,np.nan)
    ym=gs.ym.reindex(sid).values
    tot=np.average((y-m['mean'])**2,weights=w); btw=np.average((ym-m['mean'])**2,weights=w)
    m['between_pct']=100*btw/tot
    k=gs.dropna(); X=np.column_stack([np.ones(len(k)),k.em.values]); sw=np.sqrt(k.W.values)
    b=np.linalg.lstsq(X*sw[:,None],k.ym.values*sw,rcond=None)[0]; res=k.ym.values-X@b; yb=np.average(k.ym.values,weights=k.W.values)
    m['school_slope']=b[1]; m['school_r2']=100*(1-np.sum(k.W.values*res**2)/np.sum(k.W.values*(k.ym.values-yb)**2))
    return m

out={}
for code,name in NAMES.items():
    g=d[d.CNT==code].reset_index(drop=True)
    e=g.ESCS.values; w0=g.W_FSTUWT.values; ok=~np.isnan(e)
    cuts=[wq(e[ok],w0[ok],q) for q in (0.25,0.5,0.75)]
    quart=np.where(ok,1+(e>=cuts[0]).astype(int)+(e>=cuts[1]).astype(int)+(e>=cuts[2]).astype(int),0)
    res={}
    for subj in ['MATH','READ','SCIE']:
        keys=None; TH=[];U=[]
        for p in range(1,11):
            y=g[f'PV{p}{subj}'].values
            if subj!='MATH':
                th=np.array([np.average(y,weights=g[c].values) for c in RW]); keys=['mean']
                TH.append(th[0:1]); U.append(((th[1:]-th[0])**2).sum()/20); continue
            reps=[metrics(g,y,g[c].values,quart) for c in RW]
            keys=list(reps[0].keys()); A=np.array([[r[k] for k in keys] for r in reps])
            TH.append(A[0]); U.append(((A[1:]-A[0])**2).sum(0)/20)
        TH=np.array(TH); est=TH.mean(0); se=np.sqrt(np.mean(U,0)+1.1*TH.var(0,ddof=1))
        for k,v,s in zip(keys,np.atleast_1d(est),np.atleast_1d(se)):
            key=k if subj=='MATH' else f'{subj.lower()}_{k}'
            res[key]={'est':round(float(v),1),'se':round(float(s),2),'lo':round(float(v-1.96*s),1),'hi':round(float(v+1.96*s),1)}
    res['n']=int(len(g)); res['n_schools']=int(g.CNTSCHID.nunique())
    out[name]=res; print(name,{k:(v['est'],v['se']) for k,v in res.items() if isinstance(v,dict)},flush=True)
json.dump(out,open(os.path.expanduser('~/work/results_se.json'),'w'),indent=1,ensure_ascii=False)
print('saved')
