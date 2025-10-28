# pythia/biochar_model.py

def _interpolate(x, x_points, y_points):
    """
    Performs linear interpolation.
    """
    if x <= x_points[0]:
        return y_points[0]
    if x >= x_points[-1]:
        return y_points[-1]

    for i in range(len(x_points) - 1):
        if x_points[i] <= x < x_points[i+1]:
            y = y_points[i] + (x - x_points[i]) * (y_points[i+1] - y_points[i]) / (x_points[i+1] - x_points[i])
            return y
    return y_points[-1]

def calculate_biochar_impact(biochar_rate, years_since_application):
    """
    Calculates the impact of biochar on maize growth based on application rate
    and time since application.

    The model is based on the findings from "Long-term effects of biochar
    application on the growth and physiological characteristics of maize"
    (Cong et al., 2023).

    Args:
        biochar_rate (float): Biochar application rate in t ha-1.
        years_since_application (int): Years since biochar was applied.

    Returns:
        dict: A dictionary with impact factors for yield and biomass.
    """

    # Data points from the paper for yield factor
    # Short-term (new application)
    short_term_rates = [0, 15.75, 31.50, 63.00, 126.00]
    short_term_yield_factors = [1.0, 1.012, 1.0846, 1.032, 0.6871]

    # Long-term (7 years after application)
    long_term_rates = [0, 15.75, 31.50, 63.00, 126.00]
    long_term_yield_factors = [1.0, 1.3325, 1.4038, 1.4580, 1.6294]

    # Data points for biomass factor
    # Short-term: estimates from paper text and Figure 3A
    short_term_biomass_factors = [1.0, 1.12, 1.2222, 0.96, 0.60]

    # Long-term: estimates from paper text and Figure 3B
    long_term_biomass_factors = [1.0, 1.14, 1.25, 1.39, 1.57]

    # Interpolate to get factors for the given biochar_rate
    st_yield_factor = _interpolate(biochar_rate, short_term_rates, short_term_yield_factors)
    lt_yield_factor = _interpolate(biochar_rate, long_term_rates, long_term_yield_factors)
    st_biomass_factor = _interpolate(biochar_rate, short_term_rates, short_term_biomass_factors)
    lt_biomass_factor = _interpolate(biochar_rate, long_term_rates, long_term_biomass_factors)

    # Interpolate between short-term and long-term based on years_since_application
    # Assuming linear transition from year 0 to year 7.
    if years_since_application < 0:
        years_since_application = 0
        
    if years_since_application >= 7:
        yield_factor = lt_yield_factor
        biomass_factor = lt_biomass_factor
    else:
        weight = years_since_application / 7.0
        yield_factor = st_yield_factor * (1 - weight) + lt_yield_factor * weight
        biomass_factor = st_biomass_factor * (1 - weight) + lt_biomass_factor * weight

    return {
        'yield_factor': yield_factor,
        'biomass_factor': biomass_factor,
    }
