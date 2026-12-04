"""Regras manuais da última versão do estudo, com churn como classe positiva."""


def predicts_churn(
    contract: str, online_security: str, tenure: int, monthly_charges: float
) -> bool:
    """Retorna True se a regra prevê cancelamento."""
    if contract == "Two year":
        return False
    if contract == "Month-to-month":
        return True
    if online_security == "Yes":
        return False
    if online_security == "No internet service":
        return True
    if tenure > 36:
        return False
    if tenure < 12:
        return True
    return monthly_charges <= 1500
