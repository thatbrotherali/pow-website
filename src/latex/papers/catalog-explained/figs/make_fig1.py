"""Figure 1: how far the medium's active pressure is lowered, Delta P/P0 = 2GM/(c^2 r), at each stage from the cosmos to the proton."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import *
plt.rcParams.update({"font.family":"Inter","font.size":8})
G=6.674e-11; c=2.99792458e8; Ms=1.989e30; AU=1.496e11; kpc=3.0857e19
d=lambda M,r:2*G*M/(c*c*r)
rows=[("Milky Way, at its relaxation boundary (8 kpc)", d(6e10*Ms,8.35*kpc), "C0"),
("Sun, at its relaxation boundary (7,000 AU)", d(Ms,7030*AU), "C0"),
("Black hole horizon", 1.0, "C3"),
("Last stable orbit", 1/3, "C3"),
("Neutron star surface (2 solar masses)", 0.5, "C3"),
("White dwarf surface (Sirius B)", d(1.017*Ms,5.6e6), "C1"),
("Sun's surface", d(Ms,6.957e8), "C1"),
("Mercury's orbit", 5.32e-8, "C2"),
("Earth's orbit (the Sun's field)", 1.97e-8, "C2"),
("Earth's surface (its own field)", d(5.972e24,6.371e6), "C2"),
("GPS orbit (the Earth's field)", d(5.972e24,2.656e7), "C2"),
("A laboratory: one metre of height", 9.81/c**2, "C4"),
("A neutron bouncing 14 micrometres", 9.81*14e-6/c**2, "C4"),
("A proton's own field, at its radius", d(1.6726e-27,8.4e-16), "C5")]
fig,ax=plt.subplots(figsize=(7.2,4.6))
y=list(range(len(rows)))[::-1]
for yi,(lab,val,col) in zip(y,rows):
    ax.plot([1e-40,val],[yi,yi],color="#DDDAD3",lw=1,zorder=1)
    ax.scatter([val],[yi],s=28,color={"C0":"#1F5FAD","C1":"#C8650A","C2":"#2E7D4F","C3":"#7A2E8C","C4":"#555555","C5":"#A23B3B"}[col],zorder=3)
    ax.text(val*2.2,yi,f"{val:.1e}".replace("e-0","e-").replace("e+00","").replace("1.0e","1e") if val<0.99 else "1",va="center",fontsize=7,color="#333")
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows])
ax.set_xscale("log"); ax.set_xlim(1e-40,30)
ax.set_xlabel(r"How far the medium's active pressure is lowered, $\Delta P/P_0 = 2GM/c^2r$")
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout()
for ext in ("pdf","svg","png"): fig.savefig(f"figs/fig1-depth.{ext}",dpi=200)
