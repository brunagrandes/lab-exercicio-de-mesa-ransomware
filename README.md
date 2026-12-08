# Laboratório: Exercício de Mesa de Ransomware

**Laboratório de GRC · Série Construtora Alicerce · Continuidade de negócios e resposta a incidentes**

Simulação de um ataque de ransomware em cinco etapas para testar decisões, comunicação e continuidade do negócio, com análise de impacto no negócio (BIA).

> O exercício é simulado. A Construtora Alicerce, os participantes e os fatos são fictícios. Num exercício de mesa ninguém mexe nos sistemas: a equipe discute o que faria em cada momento.

📽️ **Apresentação:** [lab-exercicio-de-mesa-ransomware.pdf](lab-exercicio-de-mesa-ransomware.pdf)

---

## Estrutura do repositório

```
lab-exercicio-de-mesa-ransomware/
├── dados/
│   └── bia.csv                    # processos críticos: MTPD, RTO, RPO e capacidade atual
├── exercicio/
│   └── roteiro.md                 # roteiro da facilitadora, com os 5 injects e as perguntas
├── bia.py                         # compara o que o negócio precisa com o que a empresa consegue
└── lab-exercicio-de-mesa-ransomware.pdf
```

**Como rodar:** `python bia.py` (Python 3, sem bibliotecas extras).

## O formato

**Duas horas, uma mesa e nenhum sistema ligado.**

| | |
|---|---|
| **Objetivo** | Testar a resposta a um ataque de ransomware e conferir se a análise de impacto no negócio (BIA) se sustenta na prática. |
| **Participantes** | Diretora financeira, gerente de projetos, analista de TI, coordenadora de RH e advogado externo. Eu atuo como facilitadora. |
| **Regras** | Ninguém é culpado. Cada decisão usa só a informação daquele momento. As lacunas são anotadas, não resolvidas na hora. |

## Análise de impacto no negócio (BIA)

**Metade dos processos críticos não volta a tempo.**

| Processo | Sistema | MTPD | RTO | RPO | Hoje | Situação |
|---|---|:-:|:-:|:-:|:-:|---|
| Projetos nos canteiros | Nuvem de projetos | 48h | 24h | 4h | 8h | 🔵 Atende |
| E-mail | E-mail (SaaS) | 48h | 24h | 24h | 4h | 🔵 Atende |
| Compras de materiais | ERP | 72h | 48h | 24h | 96h | 🔴 Não cumpre o RTO |
| Pagamento de fornecedores | ERP | 120h | 48h | 24h | 96h | 🔴 Não cumpre o RTO |
| Faturamento de medições | ERP | 168h | 72h | 24h | 96h | 🔴 Não cumpre o RTO |
| Folha de pagamento | Folha (SaaS) | 240h | 120h | 24h | 24h | 🔵 Atende |

**MTPD:** tempo máximo de parada tolerável. **RTO:** prazo para voltar a funcionar. **RPO:** quanto de dados se pode perder. **Hoje:** tempo estimado de restauração, com o backup funcionando.

## A simulação: cinco injects

Inject é cada nova informação que a facilitadora entrega à mesa, mudando o cenário e forçando novas decisões. O roteiro completo está em [`exercicio/roteiro.md`](exercicio/roteiro.md).

| Quando | O que acontece |
|---|---|
| **Segunda, 7h40** | Os tablets do canteiro não abrem os projetos. Aparece uma nota de resgate |
| **Segunda, 9h** | O servidor de backup, na mesma rede, também foi criptografado |
| **Segunda, 11h** | Os criminosos pedem resgate e mostram trechos de contratos de clientes |
| **Segunda, 15h** | O maior cliente pergunta se as plantas vazaram. Um jornalista liga |
| **Quarta** | Projetos voltam pela nuvem. Do ERP, só uma cópia de 10 dias atrás |

## Decisões e lacunas

| Inject | Decisão da mesa | Lacuna revelada |
|---|---|---|
| Seg 7h40 | Isolar o servidor e desligar a rede da sede | Ninguém sabia quem podia autorizar: 50 minutos de discussão |
| Seg 9h | Acionar o fornecedor do ERP e procurar cópias fora da rede | Não havia backup offline |
| Seg 11h | Não negociar sem jurídico e polícia. Tratar como incidente com dados pessoais: ANPD e titulares em até 3 dias úteis | Ninguém sabia o prazo da ANPD nem tinha o contato do jurídico fora do horário |
| Seg 15h | Diretora financeira como porta-voz, com mensagem única aprovada pelo jurídico | Sem modelo de comunicado nem lista de contatos dos clientes |
| Quarta | Refazer 10 dias de lançamentos a partir de notas e extratos. Trocar senhas antes de religar | Perda real de 10 dias de dados, contra o limite de 24 horas |

## O principal achado

**O backup estava na mesma rede que deveria proteger.**

A BIA já mostrava que o ERP levaria 96 horas para voltar, com o backup funcionando. No exercício, o backup foi criptografado junto, e a única saída foi uma cópia de 10 dias atrás guardada pelo fornecedor. O limite aceitável era perder 24 horas de dados.

## Plano de melhorias

| Frente | O que fazer |
|---|---|
| **Backup** (ISO 27001 A.8.13) | Regra 3-2-1: três cópias, duas mídias, uma fora da rede · Teste de restauração do ERP todo mês · Meta: voltar em até 48 horas |
| **Continuidade** (A.5.29, A.5.30) | Autoridade escrita para isolar a rede · Lista de contatos de emergência, impressa · Modo manual para pagamentos urgentes |
| **Comunicação** (Res. ANPD 15/2024) | Modelos para ANPD, titulares e clientes · Porta-voz definido com antecedência · Novo exercício em seis meses |

## O que aprendi

1. **A BIA só vale se for testada.** No papel, o backup existia. Na simulação, ele foi junto com o resto.
2. **Na crise, decidir é o gargalo.** A maior demora não foi técnica: foi descobrir quem podia mandar desligar a rede.
3. **Ransomware hoje também é vazamento.** Com a ameaça de publicar contratos, o caso passa a envolver a LGPD e a ANPD.
4. **Exercício barato evita crise cara.** Duas horas de mesa revelaram lacunas que, num ataque real, custariam semanas.

## Referências

- NIST SP 800-84: guia para exercícios e testes de planos de TI
- NIST SP 800-61: tratamento de incidentes de segurança
- ISO 22301: gestão da continuidade de negócios
- ISO/IEC 27001:2022, Anexo A: controles A.5.29, A.5.30 e A.8.13
- Resolução CD/ANPD nº 15/2024: comunicação de incidente de segurança

---

**Autora:** Bruna Grandes Rodrigues · Arquiteta e urbanista · Cisco CCST Cybersecurity
📧 brunagrandesr@gmail.com · Dezembro de 2026
