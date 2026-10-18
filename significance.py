# Significance for joint capitals model, PISA method: 10 PVs + 80 BRR (Fay) replicate weights
import pyreadstat, pandas as pd, numpy as np, os
SAV=os.path.expanduser('~/pisa/CY09_MS_STU_PUF.sav')
rw=[f'W_FSTURWT{i}' for i in range(1,81)]
d=pd.read_csv(os.path.expanduser('~/mnt/Downloads/pisa_project/ukraine_capitals.csv'))
parts=[]
for df,_ in pyreadstat.read_file_in_chunks(pyreadstat.read_sav,SAV,chunksize=100000,usecols=['CNT','CNTSTUID']+rw,apply_value_formats=False):
    parts.append(df[df.CNT=='QUA'])
r=pd.concat(parts).reset_index(drop=True); d=d.reset_index(drop=True)
d[rw]=r[rw].values
xs=['HISEI','PAREDINT','BOOKS','HOMEPOS']
d=d.dropna(subset=xs+['W_FSTUWT'])
X=d[xs].values; mu=X.mean(0); sd=X.std(0); X=(X-mu)/sd; X1=np.column_stack([np.ones(len(X)),X])
def fit(y,w):
    s=np.sqrt(w); return np.linalg.lstsq(X1*s[:,None],y*s,rcond=None)[0][1:]
est=[];samp=[]
for i in range(1,11):
    y=d[f'PV{i}MATH'].values; b=fit(y,d.W_FSTUWT.values); est.append(b)
    reps=np.array([fit(y,d[w].values) for w in rw]); samp.append(((reps-b)**2).sum(0)/(80*0.25))
est=np.array(est); B=est.mean(0); U=np.mean(samp,0); Bv=est.var(0,ddof=1)
se=np.sqrt(U+(1+1/10)*Bv)
names={'HISEI':'Parents occupation','PAREDINT':'Parents education','BOOKS':'Books at home','HOMEPOS':'Home possessions'}
print(f'n={len(d)}  MATH, points per 1 SD')
for k,b,s in zip(xs,B,se):
    t=b/s; print(f'{names[k]:20s} b={b:6.1f}  SE={s:4.1f}  95%CI=[{b-1.96*s:6.1f},{b+1.96*s:6.1f}]  t={t:5.1f}  {"significant" if abs(t)>1.96 else "NOT significant"}')
