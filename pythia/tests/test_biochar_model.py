from pythia import biochar_model

def test_calculate_biochar_impact_new_application():
    # Test new application (year 0)
    impact = biochar_model.calculate_biochar_impact(31.50, 0)
    assert abs(impact['yield_factor'] - 1.0846) < 1e-4
    assert abs(impact['biomass_factor'] - 1.2222) < 1e-4

    impact = biochar_model.calculate_biochar_impact(126.00, 0)
    assert abs(impact['yield_factor'] - 0.6871) < 1e-4
    assert abs(impact['biomass_factor'] - 0.60) < 1e-4

def test_calculate_biochar_impact_long_term_application():
    # Test long-term application (year 7)
    impact = biochar_model.calculate_biochar_impact(31.50, 7)
    assert abs(impact['yield_factor'] - 1.4038) < 1e-4
    assert abs(impact['biomass_factor'] - 1.25) < 1e-4

    impact = biochar_model.calculate_biochar_impact(126.00, 8) # test >= 7
    assert abs(impact['yield_factor'] - 1.6294) < 1e-4
    assert abs(impact['biomass_factor'] - 1.57) < 1e-4

def test_calculate_biochar_impact_interpolation_rate():
    # Test interpolation between rates
    impact = biochar_model.calculate_biochar_impact(23.625, 0) # halfway between 15.75 and 31.50
    expected_yield = 1.012 + (1.0846 - 1.012) / 2
    assert abs(impact['yield_factor'] - expected_yield) < 1e-4

def test_calculate_biochar_impact_interpolation_year():
    # Test interpolation between years
    impact = biochar_model.calculate_biochar_impact(31.50, 3.5) # halfway between year 0 and 7
    st_yield = 1.0846
    lt_yield = 1.4038
    expected_yield = st_yield * 0.5 + lt_yield * 0.5
    assert abs(impact['yield_factor'] - expected_yield) < 1e-4

def test_calculate_biochar_impact_edge_cases():
    # Test zero rate
    impact = biochar_model.calculate_biochar_impact(0, 5)
    assert abs(impact['yield_factor'] - 1.0) < 1e-4
    assert abs(impact['biomass_factor'] - 1.0) < 1e-4

    # Test rate > max rate
    impact = biochar_model.calculate_biochar_impact(150, 0)
    assert abs(impact['yield_factor'] - 0.6871) < 1e-4

    # Test negative years
    impact = biochar_model.calculate_biochar_impact(31.50, -1)
    assert abs(impact['yield_factor'] - 1.0846) < 1e-4
