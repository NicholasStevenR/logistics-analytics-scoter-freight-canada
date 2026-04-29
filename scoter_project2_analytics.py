import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED=1805
OUT=os.path.join(os.path.dirname(__file__),"chart_p2.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"

rng=np.random.default_rng(SEED)
print(f"Chart script SEED={SEED}, OUT={OUT}")

from matplotlib.patches import Patch
chs=["Ch.34","Ch.28","Ch.39","Ch.38","Ch.73","Ch.84"]
vols=[1200,800,600,400,300,200]; mfn=[6.5,0.0,6.5,0.0,6.5,0.0]
v=(np.array(vols,dtype=float)+rng.normal(0,40,len(vols))).clip(80)
colors_b=[TEAL if m==0.0 else AMBER for m in mfn]
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY)
bars=ax1.bar(chs,v,color=colors_b,edgecolor=NAVY,linewidth=0.6); ax1.set_facecolor(LGREY)
ax1.set_title("Shipment Volume by HS Chapter",color=NAVY,fontweight="bold",fontsize=10)
ax1.set_ylabel("Shipments (units)",color=SLATE); ax1.tick_params(axis="x",labelsize=8)
for b,val in zip(bars,v):
    ax1.text(b.get_x()+b.get_width()/2,b.get_height()+15,f"{int(val):,}",ha="center",va="bottom",fontsize=7,color=NAVY)
lh=[Patch(color=TEAL,label="0% MFN"),Patch(color=AMBER,label="6.5% MFN")]
ax1.legend(handles=lh,fontsize=8,loc="upper right")
duty=v*np.array(mfn)/100*850
ax2.bar(chs,duty,color=[RED if d>0 else SLATE for d in duty],edgecolor=NAVY,linewidth=0.6)
ax2.set_facecolor(LGREY); ax2.set_title("Estimated Duty Exposure (CAD)",color=NAVY,fontweight="bold",fontsize=10)
ax2.set_ylabel("Duty (CAD)",color=SLATE); ax2.tick_params(axis="x",labelsize=8)
plt.suptitle("Scoter Freight -- HS Classification & Duty Analysis",color=NAVY,fontweight="bold",fontsize=11,y=1.01)
plt.tight_layout(); plt.savefig(OUT,dpi=150,bbox_inches="tight"); plt.close(); print("Saved:",OUT)
