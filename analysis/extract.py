import pyreadstat, pandas as pd, os
SAV=os.path.expanduser('~/pisa/CY09_MS_STU_PUF.sav')
cols=['CNT','CNTSCHID','ESCS','W_FSTUWT']+[f'W_FSTURWT{i}' for i in range(1,81)]+[f'PV{i}{s}' for i in range(1,11) for s in ['MATH','READ','SCIE']]
parts=[]
for df,_ in pyreadstat.read_file_in_chunks(pyreadstat.read_sav,SAV,chunksize=100000,usecols=cols,apply_value_formats=False):
    parts.append(df[df.CNT.isin(['QUA','POL','EST','ROU'])]); print(len(parts),flush=True)
d=pd.concat(parts); d.to_pickle(os.path.expanduser('~/work/four.pkl')); print('done',d.CNT.value_counts().to_dict(),flush=True)
