import argparse
import math

from .rules import predicts_churn


CONTRACTS = {"mensal": "Month-to-month", "anual": "One year", "bianual": "Two year"}
SECURITY = {"sim": "Yes", "não": "No", "sem internet": "No internet service"}


def predict_exploratory(internet: str, contract: str, tenure: int, payment: str) -> bool:
    if internet == "não" or contract == "mensal":
        return True
    return contract == "anual" and tenure <= 12 and payment == "cheque"


def read_choice(label, choices):
    while True:
        value = input(f"{label} ({'/'.join(choices)}): ").strip().casefold()
        if value == "nao":
            value = "não"
        if value in choices:
            return value
        print("Escolha uma das opções exibidas.")


def read_tenure():
    while True:
        try:
            months = int(input("Tempo como cliente (meses): "))
            if months >= 0:
                return months
        except ValueError:
            pass
        print("Informe um número inteiro maior ou igual a zero.")


def read_charges():
    while True:
        try:
            value = float(input("Cobrança mensal: ").replace(",", "."))
            if math.isfinite(value) and value >= 0:
                return value
        except ValueError:
            pass
        print("Informe uma cobrança mensal numérica maior ou igual a zero.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--exploratory", action="store_true", help="usa a primeira heurística")
    args = parser.parse_args()

    try:
        while True:
            contract = read_choice("Contrato", CONTRACTS)
            tenure = read_tenure()
            if args.exploratory:
                internet = read_choice("Serviço de internet", ("sim", "não"))
                payment = read_choice("Tipo de pagamento", ("cheque", "automático"))
                churn = predict_exploratory(internet, contract, tenure, payment)
            else:
                security = read_choice("Segurança online", SECURITY)
                charges = read_charges()
                churn = predicts_churn(CONTRACTS[contract], SECURITY[security], tenure, charges)
            print("Previsão de churn." if churn else "Previsão de retenção.")
            if read_choice("Avaliar outro cliente", ("sim", "não")) == "não":
                break
    except (EOFError, KeyboardInterrupt):
        return


if __name__ == "__main__":
    main()
