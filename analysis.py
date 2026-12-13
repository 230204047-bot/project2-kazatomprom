import numpy as np, pandas as pd
from scipy.stats import ttest_ind, chi2_contingency
from pathlib import Path
P=Path(__file__).resolve().parent
# Hypotheses fixed before simulation: lower coverage increases shortfall; import source increases late delivery share.
r=np.random.default_rng(230204047); n=1460
source=r.choice(['domestic','import'],n,p=[.4,.6]); demand=r.normal(1700000/n,120,n).clip(500); coverage=r.uniform(.75,1.08,n); late=r.random(n)<np.where(source=='import',.24,.12)
# All operational parameters except annual demand and domestic capacity proxy are assumptions.
d=pd.DataFrame({'record_id':range(1,n+1),'date':pd.date_range('2025-01-01',periods=365).repeat(4),'site':np.tile(['A','B','C','D'],365),'source':source,'demand_t':demand,'received_t':demand*coverage,'coverage':coverage,'price_kzt_t':r.normal(70092,6000,n).clip(10000),'late':late.astype(int),'shortfall_pct':np.clip(100*(1-coverage)+r.normal(0,5,n),0,100),'planned_index':100,'actual_index':100-np.clip(100*(1-coverage)+r.normal(0,5,n),0,100)})
d["actual_index"]=100-d["shortfall_pct"]; d=d.round(4); raw=pd.concat([d,d.iloc[:10]],ignore_index=True);raw.loc[0,'price_kzt_t']=np.nan;raw.loc[1,'price_kzt_t']=-1;raw.to_csv(P/'data_raw.csv',index=False)
x=pd.read_csv(P/'data_raw.csv').drop_duplicates('record_id');x['date']=pd.to_datetime(x.date);x.loc[x.price_kzt_t<=0,'price_kzt_t']=np.nan;x['price_kzt_t']=x.price_kzt_t.fillna(x.price_kzt_t.median());assert not x.isna().any().any(); assert np.allclose(x.actual_index+x.shortfall_pct,100);x.to_csv(P/'data_clean.csv',index=False)
a=x.loc[x.coverage<.9,'shortfall_pct'];b=x.loc[x.coverage>=.9,'shortfall_pct'];t=ttest_ind(a,b,equal_var=False); tab=pd.crosstab(x.source,x.late);chi=chi2_contingency(tab);print(len(x),len(a),len(b),a.mean(),b.mean(),t.pvalue,tab,chi.pvalue,sep='\n')
