def generate_explanation(features, prediction, offer):
    risk = prediction.get('risk', 50)
    parts = []
    income = features.get('median_monthly_income',0)
    if income > 50000:
        parts.append('High median monthly income')
    elif income > 15000:
        parts.append('Moderate income')
    else:
        parts.append('Low income - consider increasing savings or showing regular deposits')
    var = features.get('monthly_expense_std',0)
    if var < 1000:
        parts.append('Stable cashflow')
    else:
        parts.append('High cashflow variance - inconsistent income or irregular expenses')
    parts.append(f'Computed risk score: {risk}')
    parts.append(f'Offer recommended amount: {offer.get("amount")}')
    return {'explanation': ' ; '.join(parts)}
