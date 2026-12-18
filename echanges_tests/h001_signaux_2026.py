import pandas as pd, numpy as np, re
D='/mnt/project-files/hippisme/data/'
p=pd.read_parquet(D+'partants.parquet')
p=p[(p.pays=='FRA')&p.cote.notna()&p.cote_ref.notna()].copy()
p['date']=pd.to_datetime(p.date)
r=pd.read_parquet(D+'rapports.parquet')
sg=r[r.type_pari=='SIMPLE_GAGNANT'][['course_id','combinaison','dividende_1e']].copy()
sg['num']=pd.to_numeric(sg.combinaison.astype(str).str.extract(r'(\d+)')[0],errors='coerce')
sg=sg.dropna().groupby(['course_id','num']).dividende_1e.max().reset_index()
p=p.merge(sg,on=['course_id','num'],how='left')
p['gain']=p.dividende_1e.fillna(0)/100
# courses avec rapport SG
ok=set(sg.course_id); p=p[p.course_id.isin(ok)]
def mus(m):
    if not isinstance(m,str): return np.nan
    m=re.sub(r'\(\d+\)','',m)
    v=[]
    for ch,_ in re.findall(r'(\d|[DATR])([a-zA-Z])',m)[:6]:
        v.append(10 if ch in 'DATR0' else int(ch))
    return np.mean(v) if v else np.nan
p['mus_moy']=p.musique.map(mus)
p['an']=p.date.dt.year
def roi(d): return pd.Series({'n':len(d),'G':(d.gain>0).sum(),'ROI%':round(100*(d.gain.mean()-1),1)})
# 1) soutenu
s=p[p.specialite.isin(['PLAT','TROT_MONTE'])&p.cote.between(8,30)]
sout=s[(s.mus_moy>=7.34)&(s.cote<=s.cote_ref*0.85)]
print('SOUTENU plat+monté'); print(sout.groupby('an').apply(roi)); print('base cote 8-30 même spé', s.groupby('an').apply(roi).loc[2026].to_dict())
print('2026 base même cote & mus>=7.34 sans baisse', roi(s[(s.an==2026)&(s.mus_moy>=7.34)&(s.cote>s.cote_ref*0.85)]).to_dict())
# 2) D4 1re fois
t=p[p.discipline.isin(['ATTELE','MONTE'])].sort_values(['nom','date']).copy()
t['d4']=t.deferre.astype(str).str.contains('DEFERRE_ANTERIEURS_POSTERIEURS')
t['d4i']=t.d4.astype(int); t['prev_d4']=(t.groupby('nom').d4i.cumsum()-t.d4i)>0
t['k']=t.groupby('nom').cumcount()
d4=t[t.d4&~t.prev_d4&(t.k>=3)&t.cote_ref.between(15,60)]
print('D4 1re fois cote matin 15-60'); print(d4.groupby('an').apply(roi))
base=t[t.cote_ref.between(15,60)&~(t.d4&~t.prev_d4)]
print('base trot cote matin 15-60', base.groupby('an').apply(roi).loc[2026].to_dict())
# vs cote finale: gagnants attendus implicites
for nm,d in [('sout26',sout[sout.an==2026]),('d4_26',d4[d4.an==2026])]:
    print(nm,'gagnants',(d.gain>0).sum(),'attendus cote finale',round((1/d.cote).sum()*0.85,1), 'max',d.date.max().date())
