import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED=1804
OUT=os.path.join(os.path.dirname(__file__),"chart_p1.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"

rng=np.random.default_rng(SEED)
print(f"Chart script SEED={SEED}, OUT={OUT}")

months=np.arange(1,25); bv=280; sl=2.0; bo=97.0
trend=bv+sl*(months-1); seasonal=18*np.sin(2*np.pi*(months-3)/12)
vol=(trend+seasonal+rng.normal(0,12,24)).clip(50).astype(int)
otd=(bo+rng.normal(0,1.2,24)).clip(88,100)
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150,sharex=True)
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.bar(months,vol,color=TEAL,edgecolor=NAVY,linewidth=0.5,label="Shipment Volume")
ax1.set_ylabel("Shipments",color=SLATE); ax1.legend(fontsize=8)
ax1.set_title("Scoter Freight -- Shipment Volume & OTD",color=NAVY,fontweight="bold",fontsize=10)
ax2.plot(months,otd,color=AMBER,linewidth=2,marker="o",markersize=3,label="OTD %")
ax2.axhline(bo,color=RED,linestyle="--",linewidth=1.2,label=f"Base OTD {bo}%")
ax2.set_ylabel("OTD (%)",color=SLATE); ax2.set_xlabel("Month",color=SLATE)
ax2.legend(fontsize=8); ax2.set_ylim(85,101)
plt.tight_layout(); plt.savefig(OUT,dpi=150,bbox_inches="tight"); plt.close(); print("Saved:",OUT)
