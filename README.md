# Classificação de churn com regras de decisão

Classificador binário baseado em regras manuais. Usa `Contract`, `OnlineSecurity`, `tenure` e `MonthlyCharges` como atributos de entrada. A classe positiva é `Churn=Yes`.

## Avaliação

Com Python 3.10 ou superior, execute na raiz do repositório.

```bash
python -m churn data/exemplo.csv --baseline
python -m churn data/exemplo.csv --model branching
python -m churn.interactive
```

O comando calcula acurácia, precisão, recall, F1 e matriz de confusão. A opção `--baseline` compara com um classificador que sempre prevê retenção. O CSV de exemplo é sintético.

Para avaliar a primeira aba de uma planilha XLSX:

```bash
python -m pip install -r requirements.txt
python -m churn caminho/para/dados.xlsx
```

`--model` aceita `initial`, `branching` e `final`. Use `python -m churn.interactive --exploratory` para experimentar a primeira heurística, baseada em serviço de internet, contrato, permanência e pagamento.

As regras e os limiares foram definidos durante a exploração dos dados. Métricas obtidas nessa mesma base são exploratórias.
