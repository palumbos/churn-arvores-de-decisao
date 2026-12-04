def predict_initial(
    contract: str, online_security: str, tenure: int, monthly_charges: float
) -> bool:
    if contract == "Two year":
        return False
    if contract == "Month-to-month":
        return True
    if online_security == "Yes":
        return False
    if online_security == "No internet service":
        return True
    if 1 <= tenure <= 2:
        return True
    return tenure <= 45 and 199 <= monthly_charges <= 403


def predict_branching(
    contract: str, online_security: str, tenure: int, monthly_charges: float
) -> bool:
    if contract == "Two year":
        return False
    if contract == "One year":
        return online_security == "No" and 340 <= monthly_charges <= 410

    if online_security == "Yes":
        if 1 <= tenure <= 2:
            return monthly_charges >= 5000
        return tenure <= 24 and monthly_charges >= 9000

    if online_security == "No internet service":
        return tenure == 1 and 190 <= monthly_charges <= 210

    if tenure == 1:
        return monthly_charges > 50
    if 2 <= tenure <= 7:
        return not (5100 <= monthly_charges <= 6100 or 450 <= monthly_charges <= 700)
    if 8 <= tenure <= 24:
        return (
            50 < monthly_charges <= 350
            or 800 < monthly_charges <= 1100
            or monthly_charges > 7000
        )
    return (
        9900 <= monthly_charges <= 10100
        or 980 <= monthly_charges <= 1050
        or 8300 <= monthly_charges <= 8950
    )
