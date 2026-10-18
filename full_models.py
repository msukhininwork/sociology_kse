# Full regression table (MATH/READ/SCIE) with BRR SEs + robustness checks. PISA 2025, Ukraine (QUA)
import pyreadstat, pandas as pd, numpy as np, os
from math import erf, sqrt
SAV=os.path.expanduser('~/pisa/CY09_MS_STU_PUF.sav'); P=os.path.expanduser('~/mnt/Downloads/pisa_project/')
rw=[f'W_FSTURWT{i}' for i in range(1,81)]
d=pd.read_csv(P+'ukraine_capitals.csv').reset_index(drop=True)
parts=[]
for df,_ in pyreadstat.read_file_in_chunks(pyreadstat.read_sav,SAV,chunksize=100000,usecols=['CNT','ST004D01T']+rw,apply_value_formats=False):
    parts.append(df[df.CNT=='QUA'])
r=pd.concat(parts).reset_index(drop=True); d[rw]=r[rw].values; d['FEMALE']=(r.ST004D01T==1).astype(float)
pval=lambda t: 2*(1-0.5*(1+erf(abs(t)/sqrt(2))))
def model(dd,subj,xs,stdz):
    dd=dd.dropna(subset=xs+['W_FSTUWT']); X=dd[xs].values.astype(float)
    w0=dd.W_FSTUWT.values
    for j,c in enumerate(xs):
        if c in stdz:
            m=np.average(X[:,j],weights=w0); s=np.sqrt(np.average((X[:,j]-m)**2,weights=w0)); X[:,j]=(X[:,j]-m)/s
    X1=np.column_stack([np.ones(len(X)),X])
    def fit(y,w):
        s=np.sqrt(w); b=np.linalg.lstsq(X1*s[:,None],y*s,rcond=None)[0]
        res=y-X1@b; yb=np.average(y,weights=w); return b,1-np.sum(w*res**2)/np.sum(w*(y-yb)**2)
    E=[];U=[];R=[]
    for i in range(1,11):
        y=dd[f'PV{i}{subj}'].values; b,r2=fit(y,w0); E.append(b); R.append(r2)
        reps=np.array([fit(y,dd[c].values)[0] for c in rw]); U.append(((reps-b)**2).sum(0)/20)
    E=np.array(E); B=E.mean(0); se=np.sqrt(np.mean(U,0)+1.1*E.var(0,ddof=1))
    return B,se,np.mean(R),len(dd)
caps=['HISEI','PAREDINT','BOOKS','HOMEPOS']
out=[]
def run(tag,dd,subj,xs):
    B,se,r2,n=model(dd,subj,xs,caps)
    for k,c in enumerate(['const']+xs):
        out.append(dict(model=tag,subject=subj,var=c,b=round(B[k],2),se=round(se[k],2),p=round(pval(B[k]/se[k]),4),r2=round(100*r2,1),n=n))
for s in ['MATH','READ','SCIE']: run('M1 main',d,s,caps)
run('R1 +gender control',d,'MATH',caps+['FEMALE'])
run('R2 girls only',d[d.FEMALE==1],'MATH',caps)
run('R3 boys only',d[d.FEMALE==0],'MATH',caps)
run('R4 excl. 500+ books',d[d.BOOKS!=7],'MATH',caps)
t=pd.DataFrame(out); t.to_csv(P+'regression_results.csv',index=False)
print(t[t['var']!='const'].to_string(index=False))
