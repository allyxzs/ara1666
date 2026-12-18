<p align="center"><img src="assets/demo.gif" alt="ARA 1666 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1666 logo" width="120"></p>

# ARA 1666 — Construtor de Guia Botânico de Campo

**Prense a folha, pontue a ficha.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1666/actions/workflows/ci.yml/badge.svg)

## O que faz

Transforma comprimento da folha, número de flores e sua confiança de identificação em pontuação de ficha de herbário e no que ainda falta.

- **Pontuação da ficha do guia**
- **Pontos de traços das flores**
- **Confiança ainda faltante (%)**
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 1666](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Só biblioteca padrão, zero dependências. (Python)

```bash
./bin/ara1666 demo
./bin/ara1666 analyze exemplo/input.json
./bin/ara1666 grafico assets/grafico.svg
./bin/ara1666 serve   # http://127.0.0.1:16660
make check
```

## Demo determinística (dados fictícios, 2026-12-18)

```json
{
  "agente": "ara1666",
  "input": {
    "leaf_length_cm": 14,
    "flower_count": 6,
    "id_confidence_percent": 82
  },
  "metrics": [
    74.0667,
    60,
    18
  ],
  "score": 74.0667,
  "verdict": "high"
}
```

## Entrada de exemplo

Veja [`exemplo/input.json`](exemplo/input.json) — dados fictícios e fixos, totalmente offline.

| Field | Meaning | Demo value |
|---|---|---|
| `leaf_length_cm` | Comprimento da folha (cm) | 14 |
| `flower_count` | Flores observadas | 6 |
| `id_confidence_percent` | Confiança na identificação (%) | 82 |

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1666","porta":16660}` — verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/analyze` | analisa sua entrada JSON |

## Como funciona

Pontuação = 0,7 x confiança + 2 x min(flores,10) + min(folha cm,30)/3, teto 100.

## Testes

```bash
make check
```

Fórmulas do núcleo, dicionários trilíngues da página (mesmas chaves EN/PT/ES), os três READMEs e seus links, gráfico determinístico, endpoints health/demo/analyze.

## Privacidade

Roda só em `127.0.0.1`, não envia nada para lugar nenhum, sem telemetria, sem contas. Seus números nunca saem desta máquina.

## Limites honestos

> Construtor de guia educativo: nunca coma ou use uma planta com base nesta ferramenta; confirme com botânico ou flora confiável.

## Licença

MIT — veja [LICENSE](LICENSE).
