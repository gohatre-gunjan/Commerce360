from src.analytics.core import monthly

def test_mom_uses_prior_period(sample_lines):
    m=monthly(sample_lines)
    assert m.iloc[1].mom_growth==(m.iloc[1].revenue/m.iloc[0].revenue-1)
