def stock_prediction(current_stock, weekly_demand):
    if weekly_demand == 0:
        return 999, "No demand"

    days_left = (current_stock / weekly_demand) * 7

    if days_left < 5:
        status = "Critical"
    elif days_left < 10:
        status = "Warning"
    else:
        status = "Safe"

    return days_left, status