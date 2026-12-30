# Calculadora Financeira

App em [Streamlit](https://streamlit.io) de matemática financeira: juros compostos, taxa real e financiamentos.

## O que ele faz

- **Juros compostos:** valor futuro e rendimento.
- **Taxa real (Fisher):** (1 + taxa nominal) ÷ (1 + inflação) − 1.
- **Financiamento:** tabelas PRICE e SAC lado a lado, com parcela, juros, amortização, saldo devedor e total pago.

## Como rodar

Precisa de Python 3.9 ou mais novo.

```bash
git clone https://github.com/SukunaCorinthiano1910/calculadora-financeira.git
cd calculadora-financeira
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Funciona sem internet. O módulo de cálculo também tem VPL, TIR e taxa equivalente, para usar em scripts:

```python
from modulo_matematica_financeira import MatematicaFinanceira as MF
MF.valor_presente_liquido(0.10, [-50000, 15000, 18000, 20000, 22000])
```

## Limitações

- Não inclui IOF, seguros nem tarifas do financiamento, ou seja, não calcula o CET.
- É uma ferramenta educacional.

## Estrutura

| Arquivo | Conteúdo |
|---|---|
| `app.py` | Ponto de entrada do Streamlit |
| `aba_calculadora.py` | Tela |
| `modulo_matematica_financeira.py` | Cálculos (sem Streamlit, dá para usar em scripts) |
| `test_matematica_financeira.py` | Testes |
| `pagina.py` | Evita a tradução automática do navegador, que deixa textos desatualizados na tela |

## Contribuindo

Ideias, correções e melhorias são bem-vindas. Bons pontos de partida:

- aportes mensais;
- telas de VPL e TIR;
- custo efetivo total (CET).

Para contribuir:

1. Faça um *fork* e crie um branch para a sua mudança.
2. Rode os testes: `python -m pytest -q`.
3. Abra um *pull request* explicando o que mudou e por quê.

## Licença

[MIT](LICENSE): use, modifique e distribua à vontade, mantendo o aviso de autoria.
