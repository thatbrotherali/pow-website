"""Every number in the catalog paper, computed once from the inflow v^2 = 2GM/r and measured constants."""
from math import *
G=6.674e-11; c=2.99792458e8; Msun=1.989e30; AU=1.496e11; kpc=3.0857e19; yr=3.156e7; ly=9.461e15
GMs=1.32712e20; GMe=3.986004e14; Re=6.371e6; Rs=6.957e8; a0=1.2e-10; h=6.626e-34; hbar=1.0546e-34
me=9.109e-31; mp=1.6726e-27; mn=1.6749e-27
def v(GM,r): return sqrt(2*GM/r)
def dP(GM,r): return 2*GM/(c*c*r)
out={}
# cosmos
out['a0_cH0']=c*(70e3/3.0857e22)/(2*pi)
# galaxies
Mmw=6e10*Msun; out['MW_rb_kpc']=sqrt(G*Mmw/a0)/kpc; out['MW_vflat']=(G*Mmw*a0)**0.25/1e3
out['MW_dP_at_rb']=dP(G*Mmw,sqrt(G*Mmw/a0))
out['Sun_rb_AU']=sqrt(GMs/a0)/AU
# black holes
for name,M,D in [('M87',6.5e9,16.8e6*3.0857e16),('SgrA',4.0e6,8.18*kpc)]:
    rs=2*G*M*Msun/c**2; out[name+'_rs_AU']=rs/AU; out[name+'_shadow_uas']=5.196*rs/D*206265e6
# S2 precession
a=1031*AU; e=0.8843; GM=G*4.26e6*Msun
out['S2_prec_arcmin']=3*pi*2*GM/(c**2*a*(1-e*e))*180/pi*60
# Hulse-Taylor periastron advance deg/yr
Mtot=2.828378*Msun; Pb=0.322997448918*86400; eHT=0.6171334
n=2*pi/Pb; aHT=(G*Mtot/n**2)**(1/3)
out['HT_adv_deg_yr']=3*pi*2*G*Mtot/(c**2*aHT*(1-eHT**2))/(2*pi)*360*(yr/Pb)
# stars
out['Sun_v_kms']=v(GMs,Rs)/1e3; out['Sun_redshift_ms']=GMs/(Rs*c)
M_B=1.017*Msun; R_B=0.00802*Rs  # Joyce 2018 radius 0.008098? use 5,600 km
R_B=5.6e6; out['SiriusB_v_kms']=v(G*M_B,R_B)/1e3; out['SiriusB_z_kms']=G*M_B/(R_B*c)/1e3
# solar system
out['inflow_1AU']=v(GMs,AU)/1e3; out['orbit_1AU']=sqrt(GMs/AU)/1e3
aM=5.7909e10; eM=0.2056; PM=87.969*86400
dPM=dP(GMs,aM*(1-eM**2)); out['Merc_dP']=dPM; out['Merc_cent']=3*pi*dPM*206265*(100*yr/PM)
dPE=dP(GMs,AU*(1-0.0167**2)); out['Earth_dP']=dPE; out['Earth_cent']=3*pi*dPE*206265*(100)
out['bend_arcsec']=4*GMs/(c**2*Rs)*206265
r1=AU; r2=9.58*AU; b=1.6*Rs
out['shapiro_us_cassini']=2*2*GMs/c**3*log(4*r1*r2/b**2)*1e6
out['Kepler_T_yr']=2*pi*sqrt(AU**3/GMs)/yr
# planet
out['Earth_v_kms']=v(GMe,Re)/1e3; out['Earth_dP']=dP(GMe,Re); out['g']=GMe/Re**2
Mm=7.342e22; dEM=3.844e8; out['tide_moon']=2*G*Mm*Re/dEM**3; out['tide_sun']=2*GMs*Re/AU**3
out['roche_km']=2.44*Re*(5514/3344)**(1/3)/1e3
out['Moon_vesc']=v(G*Mm,1.7374e6)/1e3
# GPS
rGPS=26.56e6; grav=(GMe/c**2)*(1/Re-1/rGPS)*86400*1e6; vel=-0.5*(GMe/rGPS)/c**2*86400*1e6
out['GPS_grav']=grav; out['GPS_vel']=vel; out['GPS_net']=grav+vel
out['PR_shift']=9.81*22.5/c**2
# built world
out['hold_power_MW']=10*9.81*v(GMe,Re)/1e6
out['clock_1m']=9.81/c**2
# environment
out['water_10m_kPa']=1000*9.81*10/1e3; out['scale_height_km']=1.381e-23*288/(4.81e-26*9.81)/1e3
# human
out['pendulum_1m']=2*pi*sqrt(1/9.81); out['ball_energy_J']=7*9.81*10
out['jump_v']=sqrt(2*9.81*0.5)
# matter
out['e_loop_m']=hbar/(2*me*c); out['e_rhythm']=me*c**2/h; out['p_rhythm']=mp*c**2/h
out['deuteron_frac']=2.2246/1875.6
# neutron quantum states: lowest level height
mN=mn; out['qbounce_um']=( (hbar**2/(2*mN**2*9.81))**(1/3) )*2.338*1e6
out['qbounce_peV']=(hbar**2*mN*9.81**2/2)**(1/3)*2.338/1.602e-19*1e12
# COW phase as rhythm difference: mgh/h over flight time
lam=1.445e-10; vN=h/(mN*lam); A=0.001  # ~10 cm^2 area? use H=3cm, L=3.5cm
H=0.03; L=0.035; t=L/vN; out['COW_rad']=2*pi*mN*9.81*H*t/h
for k,val in out.items(): print(f"{k:22s} {val:.6g}")
