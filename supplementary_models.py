# Table S4 extra rows: flaw-as-factor logit, condition x order interaction, carry-over check, n = 26.
import csv, numpy as np, pandas as pd, statsmodels.api as sm, statsmodels.formula.api as smf
from scipy.stats import wilcoxon
D='data/anonymized/'
dem={r['participant_id']:int(list(r.values())[9]) for r in csv.DictReader(open(D+'demographics.csv'))}
rows=[]
for r in csv.DictReader(open(D+'sessions.csv')):
    for f in ('flaw1','flaw2'):
        rows.append(dict(pid=r['participant'],cond=r['condition'],order=int(r['order']),nb=r['notebook'],
                         flaw=r['notebook'][:4]+'_'+f,found=int(r[f+'_found']),ml=dem.get(r['participant'],0),
                         nflaws=int(r['n_flaws_found'])))
df=pd.DataFrame(rows); df['V']=(df.cond=='V').astype(int); df['second']=(df.order==2).astype(int)
for label,d in (('n24',df[df.ml>=2]),('n26',df)):
    print('=====',label, d.pid.nunique())
    # paired Wilcoxon on per-task counts
    t=d.drop_duplicates(['pid','cond']).pivot(index='pid',columns='cond',values='nflaws')
    diff=t['V']-t['T']; print('paired mean diff',round(diff.mean(),3),'wilcoxon p',round(wilcoxon(diff).pvalue,4))
    # flaw as factor, cluster-robust by participant
    m=smf.glm('found ~ V + C(flaw)',d,family=sm.families.Binomial()).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(d.pid)[0]})
    print('flaw-factor logit: OR',round(np.exp(m.params['V']),2),'CI',np.round(np.exp(m.conf_int().loc['V']).values,2),'p',round(m.pvalues['V'],4))
    # condition x order interaction (with flaw factor)
    m2=smf.glm('found ~ V*second + C(flaw)',d,family=sm.families.Binomial()).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(d.pid)[0]})
    print('V:second OR',round(np.exp(m2.params['V:second']),2),'CI',np.round(np.exp(m2.conf_int().loc['V:second']).values,2),'p',round(m2.pvalues['V:second'],4))
    # V-first vs T-first group: does T after V differ from T first?
    tt=d.drop_duplicates(['pid','cond'])
    print('T mean when T first',round(tt[(tt.cond=="T")&(tt.order==1)].nflaws.mean(),2),'n',((tt.cond=="T")&(tt.order==1)).sum(),
          '| T mean when T second (after V)',round(tt[(tt.cond=="T")&(tt.order==2)].nflaws.mean(),2))
    print('V mean when V first',round(tt[(tt.cond=="V")&(tt.order==1)].nflaws.mean(),2),'| V second',round(tt[(tt.cond=="V")&(tt.order==2)].nflaws.mean(),2))
