import pandas as pd, numpy as np
D='/mnt/project-files/hippisme/data/'
p=pd.read_parquet(D+'partants.parquet',columns=['date','reunion','course_id','hippodrome','pays','discipline','specialite','statut','num','entraineur','cote','place','nb_partants'])
p=p[(p.pays=='FRA')&(p.statut=='PARTANT')&p.entraineur.notna()&(p.entraineur!='')].copy()
p['d']=pd.to_datetime(p.date)
# 1. partants entraîneur sur [d-365, d-1]
day=p.groupby(['entraineur','d']).size().rename('n').reset_index().sort_values(['entraineur','d'])
day['cum']=day.groupby('entraineur').n.cumsum()
def n365(g):
    dd=g.d.values; c=g.cum.values
    lo=np.searchsorted(dd, dd-np.timedelta64(365,'D'), 'left')  # premier jour >= d-365
    before=np.r_[0,c][lo]; upto=c-g.n.values
    return pd.Series(upto-before, index=g.index)
day['n365']=day.groupby('entraineur',group_keys=False).apply(n365)
p=p.merge(day[['entraineur','d','n365']],on=['entraineur','d'])
# 2. dernière venue sur cet hippodrome
eh=p[['entraineur','hippodrome','d']].drop_duplicates().sort_values('d')
eh['prev']=eh.groupby(['entraineur','hippodrome']).d.shift()
p=p.merge(eh,on=['entraineur','hippodrome','d'])
p['jamais']=p.prev.isna()|((p.d-p.prev).dt.days>365)
# 3. un seul partant dans la réunion
p['nreu']=p.groupby(['date','reunion','entraineur']).num.transform('size')
p['sig']=(p.n365>=30)&p.jamais&(p.nreu==1)
# cotes et rapports
p=p[p.cote.notna()&(p.cote>1)]
p['pimp']=1/p.cote; p['pimp']/=p.groupby('course_id').pimp.transform('sum')
r=pd.read_parquet(D+'rapports.parquet')
r=r[r.type_pari.isin(['SIMPLE_GAGNANT','SIMPLE_PLACE'])].copy(); r['num']=pd.to_numeric(r.combinaison,errors='coerce')
for t,c in [('SIMPLE_GAGNANT','sg'),('SIMPLE_PLACE','sp')]:
    x=r[r.type_pari==t].groupby(['course_id','num']).dividende_1e.max().rename(c)/100
    p=p.merge(x,left_on=['course_id','num'],right_index=True,how='left')
okc=set(r[r.type_pari=='SIMPLE_GAGNANT'].course_id); p=p[p.course_id.isin(okc)]
okp=set(r[r.type_pari=='SIMPLE_PLACE'].course_id)
p['sg']=p.sg.fillna(0); p['sp']=p.sp.fillna(0)
p['win']=(p.place==1); p['top3']=p.place.between(1,3)
p['an']=p.d.dt.year
p['tr']=pd.cut(p.cote,[1,4,8,15,30,60,1e9],labels=['<4','4-8','8-15','15-30','30-60','60+'])
def st(g):
    gp=g[g.course_id.isin(okp)]
    return pd.Series({'n':len(g),'G':g.win.sum(),'att':g.pimp.sum(),'A/E':g.win.sum()/g.pimp.sum(),'SG%':100*(g.sg.mean()-1),'SP%':100*(gp.sp.mean()-1),'top3%':100*g.top3.mean(),'cote_med':g.cote.median()})
p['per']=np.where(p.an<2026,'2023-25','2026')
s=p[p.sig]
print('Signal par période'); print(s.groupby('per').apply(st).round(3).to_string())
print('Signal par an'); print(s.groupby('an').apply(st).round(3).to_string())
print('Base (tous partants) par période'); print(p.groupby('per').apply(st).round(3).to_string())
# base pondérée à même tranche de cote
for per in ['2023-25','2026']:
    a=p[p.per==per]; sa=a[a.sig]
    b=a.groupby('tr',observed=True).agg(sg=('sg','mean'),w=('win','mean'))
    w=sa.tr.value_counts(normalize=True)
    print(per,'base même cote SG%',round(100*((b.sg*w.reindex(b.index).fillna(0)).sum()-1),1))
    print(sa.groupby('tr',observed=True).apply(st).round(3).to_string())
print('Signal par discipline (toutes périodes)'); print(s.groupby(['specialite','per']).apply(st).round(3).to_string())
p[p.sig][['course_id','num','entraineur','hippodrome','cote','place','sg']].to_csv('signal.csv',index=False)
print('=== Contrôles trot attelé (même univers, condition 2 inversée ou condition 3 retirée)')
ta=p[p.specialite=='TROT_ATTELE']
for nom,m in [('signal',ta.sig),('habitué, 1 seul partant',(ta.n365>=30)&~ta.jamais&(ta.nreu==1)),('jamais venu, >=2 partants',(ta.n365>=30)&ta.jamais&(ta.nreu>=2)),('jamais venu, tous',(ta.n365>=30)&ta.jamais)]:
    print(nom); print(ta[m].groupby('per').apply(st).round(3).to_string())
