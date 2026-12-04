"""Avalia a regra manual a partir de CSV ou da primeira aba de um XLSX."""

import argparse
import csv
import math
from pathlib import Path

from .rules import predicts_churn
from .variants import predict_branching, predict_initial


COLUMNS = ("Contract", "OnlineSecurity", "tenure", "MonthlyCharges", "Churn")
MODELS = {"final": predicts_churn, "initial": predict_initial, "branching": predict_branching}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        sample = file.read(8192)
        file.seek(0)
        header = sample.partition("\n")[0]
        delimiter = ";" if ";" in header else ","
        reader = csv.reader(file, delimiter=delimiter)
        yield from reader


def read_xlsx(path):
    try:
        from openpyxl import load_workbook
    except ImportError as error:
        raise ValueError("para ler XLSX, instale: python -m pip install -r requirements.txt") from error

    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        yield from workbook.worksheets[0].values
    finally:
        workbook.close()


def evaluate(rows, predictor=predicts_churn):
    rows = iter(rows)
    header = [str(value).strip() for value in next(rows, ())]
    missing = [column for column in COLUMNS if column not in header]
    if missing:
        raise ValueError("colunas obrigatórias ausentes: " + ", ".join(missing))
    positions = [header.index(column) for column in COLUMNS]
    counts = {(True, True): 0, (True, False): 0, (False, True): 0, (False, False): 0}

    for line, row in enumerate(rows, start=2):
        if not any(value is not None and str(value).strip() for value in row):
            continue
        try:
            contract, security, tenure, charges, churn = (
                str(row[index]).strip() for index in positions
            )
            months = int(tenure)
            amount = float(charges.replace(",", "."))
            if contract not in {"Month-to-month", "One year", "Two year"}:
                raise ValueError("Contract inválido")
            if security not in {"Yes", "No", "No internet service"}:
                raise ValueError("OnlineSecurity inválido")
            if months < 0 or not math.isfinite(amount) or amount < 0:
                raise ValueError("tenure ou MonthlyCharges inválido")
            if churn not in {"Yes", "No"}:
                raise ValueError("Churn deve ser Yes ou No")
        except (ValueError, IndexError) as error:
            raise ValueError(f"linha {line}: {error}") from error
        prediction = predictor(contract, security, months, amount)
        counts[prediction, churn == "Yes"] += 1

    if not sum(counts.values()):
        raise ValueError("o arquivo não contém registros")
    return counts


def ratio(numerator, denominator):
    return numerator / denominator if denominator else 0.0


def metrics(counts):
    tp = counts[True, True]
    fp = counts[True, False]
    fn = counts[False, True]
    tn = counts[False, False]
    return {
        "Acurácia": ratio(tp + tn, tp + fp + fn + tn),
        "Precisão": ratio(tp, tp + fp),
        "Recall": ratio(tp, tp + fn),
        "F1": ratio(2 * tp, 2 * tp + fp + fn),
    }


def print_report(counts):
    for name, value in metrics(counts).items():
        print(f"{name}: {value:.2%}")
    print(
        f"Matriz de confusão: VP={counts[True, True]}, FP={counts[True, False]}, "
        f"FN={counts[False, True]}, VN={counts[False, False]}"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path, help="arquivo .csv ou .xlsx")
    parser.add_argument("--model", choices=MODELS, default="final", help="variante da árvore")
    parser.add_argument("--baseline", action="store_true", help="compara com retenção constante")
    args = parser.parse_args()
    readers = {".csv": read_csv, ".xlsx": read_xlsx}
    reader = readers.get(args.arquivo.suffix.lower())
    if reader is None:
        parser.error("informe um arquivo .csv ou .xlsx")
    try:
        counts = evaluate(reader(args.arquivo), MODELS[args.model])
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print_report(counts)
    if args.baseline:
        baseline = {
            (True, True): 0,
            (True, False): 0,
            (False, True): counts[True, True] + counts[False, True],
            (False, False): counts[True, False] + counts[False, False],
        }
        print("\nBaseline de retenção constante")
        print_report(baseline)


if __name__ == "__main__":
    main()
