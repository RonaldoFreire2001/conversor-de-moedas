# Conversor de Moedas em Python

Este projeto é um conversor de moedas que utiliza a API gratuita do [exchangerate.host](https://exchangerate.host/).

## Funcionalidades

- Converte valores entre diferentes moedas.
- Valida as moedas de origem e destino.
- Salva o histórico das conversões em arquivo `.txt`.
- Opcionalmente, salva o histórico em arquivo `.xlsx` (Excel).
- Interface de menu simples no terminal.

## Como usar

1. Execute o script `conversor.py`.
2. Escolha uma opção no menu:
   - Fazer nova conversão.
   - Ver histórico de conversões.
   - Sair do programa.
3. Para conversão, informe:
   - Valor a ser convertido.
   - Moeda original (ex: USD, BRL, EUR).
   - Moeda para qual deseja converter.

## Requisitos

- Python 3.x
- Bibliotecas:
  - `requests`
  - `openpyxl`

Você pode instalar as bibliotecas necessárias com:

```bash
pip install requests openpyxl


## Autor

Ronaldo Freire

---

Projeto feito para aprendizado e uso pessoal.
