# Optional regeneration of the three data-driven plots (figs 3-5).
# Install locally: pip install numpy pandas matplotlib
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt
root = Path(__file__).resolve().parent
src = root/'source_data'
out = root/'figures'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
p = pd.read_csv(src/'five_seed_evaluation_summary.csv')
s = pd.read_csv(src/'factorial_400_summary.csv')
orig = p[p.condition=='Original'].set_index('policy')
b = orig.loc['Baseline']; a = orig.loc['Safety-aware']
fig,ax=plt.subplots(figsize=(3.42,2.52)); x=np.arange(3);w=.34
v1=[b.success_pct,b.collision_pct,b.timeout_pct]
v2=[a.success_pct,a.collision_pct,a.timeout_pct]
ax.bar(x-w/2,v1,w,label='Baseline',edgecolor='black',linewidth=.35)
ax.bar(x+w/2,v2,w,label='Safety-aware',edgecolor='black',linewidth=.35)
ax.set(ylabel='Episodes (%)',ylim=(0,53));ax.set_xticks(x,['Success','Collision','Timeout']);ax.legend(ncol=2,frameon=False,loc='upper center',fontsize=7.4)
for i,(u,v) in enumerate(zip(v1,v2)):
 ax.text(i-w/2,u+.8,f'{u:.1f}',ha='center',fontsize=7.2);ax.text(i+w/2,v+.8,f'{v:.1f}',ha='center',fontsize=7.2)
ax.grid(axis='y',alpha=.14);ax.set_axisbelow(True)
fig.tight_layout(pad=.55);fig.savefig(out/'fig03_primary_outcomes.pdf',bbox_inches='tight');plt.close(fig)

c=p.pivot(index='condition',columns='policy',values='collision_pct').loc[['Original','Fast','Periodic reversal']]
fig,ax=plt.subplots(figsize=(3.42,2.48));x=np.arange(3)
for delta,col,label in [(-.18,'Baseline','Baseline'),(.18,'Safety-aware','Safety-aware')]:
 values=c[col].values;ax.bar(x+delta,values,.36,label=label,edgecolor='black',lw=.35)
 for i,v in enumerate(values):ax.text(i+delta,v+.8,f'{v:.1f}',ha='center',fontsize=7)
ax.set(ylabel='Collision episodes (%)',ylim=(0,65));ax.set_xticks(x,['Original','Fast','Reversal']);ax.legend(frameon=False,ncol=2,fontsize=7.4,loc='upper center');ax.grid(axis='y',alpha=.14);ax.set_axisbelow(True)
fig.tight_layout(pad=.5);fig.savefig(out/'fig04_obstacle_motion_collision.pdf',bbox_inches='tight');plt.close(fig)

s=s.set_index('model').loc[['C10_L0','C10_L8','C20_L0','C20_L8']]
fig,ax=plt.subplots(figsize=(3.42,2.55));x=np.arange(4)
for delta,col,label in [(-.18,'success_pct','Success'),(.18,'collision_pct','Collision')]:
 values=s[col].values;ax.bar(x+delta,values,.36,label=label,edgecolor='black',lw=.35)
 for i,v in enumerate(values):ax.text(i+delta,v+.6,f'{v:g}',ha='center',fontsize=6.8)
ax.set(ylabel='Episodes (%)',ylim=(0,54));ax.set_xticks(x,['C10 / L0','C10 / L8','C20 / L0','C20 / L8'],rotation=18,ha='right');ax.legend(frameon=False,ncol=2,fontsize=7.5,loc='upper right');ax.grid(axis='y',alpha=.14);ax.set_axisbelow(True)
fig.tight_layout(pad=.55);fig.savefig(out/'fig05_factorial_ablation.pdf',bbox_inches='tight');plt.close(fig)
print('Updated fig03 - fig05 from source_data.')
