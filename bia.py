"""
Laboratório de Exercício de Mesa - Construtora Alicerce (fictícia)

Compara o que cada processo crítico precisa (RTO e RPO, da análise de impacto)
com o que a empresa consegue hoje (tempo de restauração e perda de dados).

Como rodar:  python bia.py
"""
import csv

with open("dados/bia.csv", encoding="utf-8") as f:
    processos = list(csv.DictReader(f))

falhas = 0
print(f"{'Processo':<38} {'RTO':>5} {'Hoje':>5}  {'RPO':>4} {'Hoje':>5}  Situação")
for p in sorted(processos, key=lambda x: int(x["mtpd_h"])):
    rto, hoje_rto = int(p["rto_h"]), int(p["restauracao_atual_h"])
    rpo, hoje_rpo = int(p["rpo_h"]), int(p["perda_dados_atual_h"])
    problemas = []
    if hoje_rto > rto:
        problemas.append("não cumpre o RTO")
    if hoje_rpo > rpo:
        problemas.append("não cumpre o RPO")
    falhas += bool(problemas)
    situacao = ", ".join(problemas) if problemas else "atende"
    print(f"{p['processo']:<38} {rto:>4}h {hoje_rto:>4}h  {rpo:>3}h {hoje_rpo:>4}h  {situacao}")
print(f"\n{falhas} de {len(processos)} processos não atendem ao que o negócio precisa.")
