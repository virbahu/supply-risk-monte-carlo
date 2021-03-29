import numpy as np
def simulate_supply_chain(n_sims=10000,seed=42):
    rng=np.random.default_rng(seed)
    demand=rng.normal(1000,150,n_sims)
    lead_time=rng.lognormal(np.log(14),0.3,n_sims)
    supplier_disruption=rng.binomial(1,0.05,n_sims)
    disruption_duration=rng.exponential(21,n_sims)*supplier_disruption
    quality_defect_rate=rng.beta(2,98,n_sims)
    effective_supply=demand*(1-quality_defect_rate)
    effective_lt=lead_time+disruption_duration
    stockout=effective_lt>21
    revenue_at_risk=demand*50*stockout
    return {"stockout_prob":round(np.mean(stockout)*100,1),
            "avg_revenue_at_risk":round(np.mean(revenue_at_risk),0),
            "p95_lead_time":round(np.percentile(effective_lt,95),1),
            "avg_defect_rate":round(np.mean(quality_defect_rate)*100,2)}
if __name__=="__main__":
    for k,v in simulate_supply_chain().items(): print(f"{k}: {v}")
