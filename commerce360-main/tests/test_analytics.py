import pytest
from src.analytics.core import kpis,rfm,cohorts,revenue_decomposition,monthly

def test_kpis_reconcile(sample_lines):
    result=kpis(sample_lines)
    assert result["revenue"]==125
    assert result["orders"]==6
    assert result["customers"]==3
    assert result["aov"]==pytest.approx(125/6)
    assert result["repeat_rate"]==1

def test_rfm_assigns_every_customer(sample_lines):
    result=rfm(sample_lines)
    assert len(result)==3 and result.segment.notna().all()
    assert (result.monetary>0).all()

def test_cohort_month_zero_is_one(sample_lines):
    result=cohorts(sample_lines)
    assert (result[0]==1).all()

def test_revenue_decomposition_reconciles(sample_lines):
    d=revenue_decomposition(monthly(sample_lines))
    assert ((d.order_volume+d.aov_change+d.interaction-d.revenue_change).abs()<1e-8).all()

