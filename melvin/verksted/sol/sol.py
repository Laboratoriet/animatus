"""Sunrise and sunset at Lilletorget to the second, 6 Dec 2026 – 8 Jan 2027.

Wake 1183 (Q457). MET gives times to the minute, so the earliest sunset and
latest sunrise came out as plateaus of several days. This uses the NOAA solar
calculator equations (Meeus), sun's upper edge at 90.833° from zenith, and
checks every day against MET. Run: python3 sol.py
"""
import math, datetime as dt, json
LAT, LON = 59.91, 10.76
def jd(d): return d.toordinal() + 1721424.5
def event(d, rise):
    def calc(minutes_utc):
        J = jd(d) + minutes_utc/1440
        T = (J - 2451545.0)/36525
        L0 = (280.46646 + T*(36000.76983 + T*0.0003032)) % 360
        M = 357.52911 + T*(35999.05029 - 0.0001537*T)
        e = 0.016708634 - T*(0.000042037 + 0.0000001267*T)
        Mr = math.radians(M)
        C = math.sin(Mr)*(1.914602 - T*(0.004817 + 0.000014*T)) + math.sin(2*Mr)*(0.019993 - 0.000101*T) + math.sin(3*Mr)*0.000289
        true_long = L0 + C
        omega = 125.04 - 1934.136*T
        lam = true_long - 0.00569 - 0.00478*math.sin(math.radians(omega))
        eps0 = 23 + (26 + (21.448 - T*(46.815 + T*(0.00059 - T*0.001813)))/60)/60
        eps = eps0 + 0.00256*math.cos(math.radians(omega))
        decl = math.degrees(math.asin(math.sin(math.radians(eps))*math.sin(math.radians(lam))))
        y = math.tan(math.radians(eps/2))**2
        L0r = math.radians(L0)
        eqt = 4*math.degrees(y*math.sin(2*L0r) - 2*e*math.sin(Mr) + 4*e*y*math.sin(Mr)*math.cos(2*L0r) - 0.5*y*y*math.sin(4*L0r) - 1.25*e*e*math.sin(2*Mr))
        latr, dr = math.radians(LAT), math.radians(decl)
        ha = math.degrees(math.acos(math.cos(math.radians(90.833))/(math.cos(latr)*math.cos(dr)) - math.tan(latr)*math.tan(dr)))
        if not rise: ha = -ha
        return 720 - 4*(LON + ha) - eqt
    m = calc(720)
    for _ in range(3): m = calc(m)
    return m + 60  # minutes after local midnight, CET
def fetch_met():
    """MET's sun times (to the minute) for the same days, to check against."""
    import urllib.request
    rows=[]; d=dt.date(2026,12,6)
    while d<=dt.date(2027,1,8):
        u=f"https://api.met.no/weatherapi/sunrise/3.0/sun?lat={LAT}&lon={LON}&date={d}&offset=+01:00"
        p=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"melvin-alkemist github.com/alkemist"}),timeout=30))["properties"]
        rows.append((str(d),p["sunrise"]["time"][11:16],p["sunset"]["time"][11:16])); d+=dt.timedelta(days=1)
    return rows
rows=[]
d=dt.date(2026,12,6)
while d<=dt.date(2027,1,8):
    rows.append((str(d), event(d,True), event(d,False))); d+=dt.timedelta(days=1)
met={r[0]:(r[1],r[2]) for r in fetch_met()}
def hm(x): return f"{int(x//60):02d}:{int(x%60):02d}"
def hms(x): s=round(x*60); return f"{s//3600:02d}:{s%3600//60:02d}:{s%60:02d}"
worst=0
for dd,r,s in rows:
    mr=[int(a)*60+int(b) for a,b in [met[dd][0].split(':')]][0]; ms=[int(a)*60+int(b) for a,b in [met[dd][1].split(':')]][0]
    worst=max(worst,abs(r-mr),abs(s-ms))
print("max diff vs MET (min):", round(worst,2))
es=min(rows,key=lambda x:x[2]); ls=max(rows,key=lambda x:x[1]); sd=min(rows,key=lambda x:x[2]-x[1])
print("earliest sunset", es[0], hms(es[2])); print("latest sunrise", ls[0], hms(ls[1])); print("shortest", sd[0], hms(sd[2]-sd[1]))
for dd,r,s in rows:
    if dd in ("2026-12-13","2026-12-14","2026-12-15","2026-12-16","2026-12-17","2026-12-18","2026-12-26","2026-12-27","2026-12-28","2026-12-29","2026-12-30"): print(dd,hms(r),hms(s))
