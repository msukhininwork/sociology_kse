import pandas as pd, numpy as np, os, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
P=os.path.expanduser('~/mnt/Downloads/pisa_project/')
d=pd.read_csv(P+'ukraine_capitals.csv')
BLUE='#2a78d6'; GRAY='#a9a8a3'; INK='#0b0b0b'; INK2='#52514e'; BG='#fcfcfb'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.edgecolor':INK2,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'figure.facecolor':BG,'axes.facecolor':BG})
# Chart 1: math score by books at home
lab=['None','1–10','11–25','26–100','101–200','201–500','500+']
m=[];n=[]
for k in range(1,8):
    g=d[d.BOOKS==k]; n.append(len(g))
    m.append(np.mean([np.average(g[f'PV{i}MATH'],weights=g.W_FSTUWT) for i in range(1,11)]))
fig,ax=plt.subplots(figsize=(8,4.6))
cols=[BLUE]*6+[GRAY]
bars=ax.bar(lab,m,color=cols,width=0.62,edgecolor=BG,linewidth=2)
for b,v,k in zip(bars,m,n):
    ax.text(b.get_x()+b.get_width()/2,v+5,f'{v:.0f}',ha='center',color=INK,fontsize=11,fontweight='bold')
    ax.text(b.get_x()+b.get_width()/2,12,f'n={k}',ha='center',color='white',fontsize=8.5)
ax.set_ylim(0,520); ax.set_ylabel('Mean mathematics score (PISA)')
ax.set_xlabel('Number of books at home')
ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color='#e6e5e1',linewidth=0.8); ax.set_axisbelow(True)
ax.set_title('Ukrainian 15-year-olds: more books at home, higher maths scores',loc='left',color=INK,fontsize=13,fontweight='bold',pad=26)
ax.text(0,1.035,'PISA 2025, Ukrainian regions (17 of 27), weighted, averaged over 10 plausible values. Grey bar: small group (n=157).',transform=ax.transAxes,fontsize=8.5,color=INK2)
plt.tight_layout(); plt.savefig(P+'chart1_books_math.png',dpi=200); plt.close()
# Chart 2: coefficients with 95% CI (from significance.py, MATH, joint model)
names=['Books at home\n(cultural capital)','Parents\' education\n(cultural capital)','Parents\' occupation\n(class position)','Home possessions\n(economic capital)']
b=[15.7,13.2,11.9,-1.0]; lo=[12.8,10.7,8.9,-4.0]; hi=[18.6,15.7,15.0,2.1]
fig,ax=plt.subplots(figsize=(8,4.4)); y=np.arange(len(b))[::-1]
for yi,bi,l,h in zip(y,b,lo,hi):
    c=BLUE if l>0 else GRAY
    ax.plot([l,h],[yi,yi],color=c,linewidth=2.5,solid_capstyle='round')
    ax.plot(bi,yi,'o',color=c,markersize=10,markeredgecolor=BG,markeredgewidth=2)
    ax.text(h+0.8,yi,f'{bi:+.1f}'+('' if l>0 else '  (not significant)'),va='center',color=INK,fontsize=10.5)
ax.axvline(0,color=INK2,linewidth=1)
ax.set_yticks(y); ax.set_yticklabels(names); ax.set_xlim(-6,26); ax.set_ylim(-0.6,3.5)
ax.set_xlabel('Maths score points per 1 SD increase, other capitals held constant (95% CI)')
ax.spines[['top','right','left']].set_visible(False); ax.tick_params(axis='y',length=0); ax.grid(axis='x',color='#e6e5e1',linewidth=0.8); ax.set_axisbelow(True)
ax.set_title('Cultural capital, not wealth, predicts scores',loc='left',color=INK,fontsize=13,fontweight='bold',pad=26)
ax.text(0,1.035,'Joint weighted regression, n=5,161. SEs: 80 BRR replicate weights × 10 plausible values.',transform=ax.transAxes,fontsize=8.5,color=INK2)
plt.tight_layout(); plt.savefig(P+'chart2_capitals_coef.png',dpi=200); plt.close()
print('ok')
