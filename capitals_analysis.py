# PISA 2025, Ukraine (QUA): which form of capital matters most for scores?
import pyreadstat, pandas as pd, numpy as np
SAV = __import__('os').path.expanduser('~/pisa/CY09_MS_STU_PUF.sav')
pv = [f'PV{i}{s}' for i in range(1,11) for s in ['MATH','READ','SCIE']]
cols = ['CNT','CNTSCHID','ESCS','HISEI','PAREDINT','HOMEPOS','ST255Q01JA','ST250Q01JA','ST250Q02JA','ST250Q05JA','W_FSTUWT'] + pv
parts=[]
for df,_ in pyreadstat.read_file_in_chunks(pyreadstat.read_sav, SAV, chunksize=100000, usecols=cols, apply_value_formats=False):
    parts.append(df[df.CNT=='QUA'])
u = pd.concat(parts)
for c in ['ST255Q01JA','ST250Q01JA','ST250Q02JA','ST250Q05JA']:
    u.loc[u[c]>7, c] = np.nan
u['BOOKS'] = u.ST255Q01JA                       # 1 none ... 7 500+
for c,n in [('ST250Q01JA','OWNROOM'),('ST250Q02JA','COMPUTER'),('ST250Q05JA','INTERNET')]:
    u[n] = (u[c]==1).astype(float).where(u[c].notna())
u.to_csv(__import__('os').path.expanduser('~/mnt/Downloads/pisa_project/ukraine_capitals.csv'), index=False)

def wls(d, y, xs, w='W_FSTUWT', std=True):
    d = d.dropna(subset=xs+[y,w]); W=d[w].values
    X = d[xs].values.astype(float); Y=d[y].values
    if std:
        mu=np.average(X,axis=0,weights=W); sd=np.sqrt(np.average((X-mu)**2,axis=0,weights=W)); X=(X-mu)/sd
    X1=np.column_stack([np.ones(len(X)),X]); sw=np.sqrt(W)
    b=np.linalg.lstsq(X1*sw[:,None],Y*sw,rcond=None)[0]
    res=Y-X1@b; ybar=np.average(Y,weights=W)
    r2=1-np.sum(W*res**2)/np.sum(W*(Y-ybar)**2)
    return b[1:], r2, len(d)

def pvavg(d, subj, xs):
    B=[];R=[]
    for i in range(1,11):
        b,r2,n=wls(d,f'PV{i}{subj}',xs); B.append(b); R.append(r2)
    return np.mean(B,axis=0), np.mean(R), n

caps = {'HISEI':'Occupation of parents (class)','PAREDINT':'Parental education (years)',
        'BOOKS':'Books at home (cultural)','HOMEPOS':'Home possessions (economic)',
        'COMPUTER':'Computer for school','INTERNET':'Home internet','OWNROOM':'Own room'}
for subj in ['MATH','READ','SCIE']:
    print(f'\n===== {subj}: one capital at a time (score points per 1 SD, R2%) =====')
    for k,lab in caps.items():
        b,r2,n=pvavg(u,subj,[k]); print(f'{lab:32s} {b[0]:6.1f}  R2={100*r2:4.1f}%  n={n}')
    xs=['HISEI','PAREDINT','BOOKS','HOMEPOS']
    b,r2,n=pvavg(u,subj,xs)
    print(f'--- all four together (n={n}, R2={100*r2:.1f}%) ---')
    for k,v in zip(xs,b): print(f'{caps[k]:32s} {v:6.1f}')
    b,r2,n=pvavg(u,subj,['ESCS']); print(f'ESCS alone for reference: {b[0]:.1f}, R2={100*r2:.1f}%, n={n}')

print('\n===== Mean MATH score by books at home =====')
lab={1:'none',2:'1-10',3:'11-25',4:'26-100',5:'101-200',6:'201-500',7:'500+'}
for k in range(1,8):
    g=u[u.BOOKS==k]
    m=np.mean([np.average(g[f'PV{i}MATH'],weights=g.W_FSTUWT) for i in range(1,11)])
    print(f'{lab[k]:8s} n={len(g):5d} share={100*g.W_FSTUWT.sum()/u[u.BOOKS.notna()].W_FSTUWT.sum():5.1f}%  math={m:5.0f}')
