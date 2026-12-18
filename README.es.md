<p align="center"><img src="assets/demo.gif" alt="ARA 1666 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1666 logo" width="120"></p>

# ARA 1666 — Constructor de Guía Botánica de Campo

**Prensa la hoja, puntúa la ficha.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1666/actions/workflows/ci.yml/badge.svg)

## Qué hace

Convierte longitud de hoja, número de flores y tu confianza de identificación en puntuación de ficha de herbario y lo que aún falta.

- **Puntuación de la ficha de guía**
- **Puntos de rasgos de flores**
- **Confianza aún faltante (%)**
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 1666](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Solo biblioteca estándar, cero dependencias. (Python)

```bash
./bin/ara1666 demo
./bin/ara1666 analyze exemplo/input.json
./bin/ara1666 grafico assets/grafico.svg
./bin/ara1666 serve   # http://127.0.0.1:16660
make check
```

## Demo determinista (datos ficticios, 2026-12-18)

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

## Entrada de ejemplo

Mira [`exemplo/input.json`](exemplo/input.json) — datos ficticios y fijos, totalmente sin conexión.

| Field | Meaning | Demo value |
|---|---|---|
| `leaf_length_cm` | Longitud de la hoja (cm) | 14 |
| `flower_count` | Flores observadas | 6 |
| `id_confidence_percent` | Confianza en la identificación (%) | 82 |

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1666","porta":16660}` — verificación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/analyze` | analiza tu entrada JSON |

## Cómo funciona

Puntuación = 0,7 x confianza + 2 x min(flores,10) + min(hoja cm,30)/3, tope 100.

## Pruebas

```bash
make check
```

Fórmulas del núcleo, diccionarios trilingües de la página (mismas claves EN/PT/ES), los tres README y sus enlaces, gráfico determinista, endpoints health/demo/analyze.

## Privacidad

Funciona solo en `127.0.0.1`, no envía nada a ningún sitio, sin telemetría, sin cuentas. Tus números nunca salen de esta máquina.

## Límites honestos

> Constructor de guía educativo: nunca comas ni uses una planta con esta herramienta; confirma con un botánico o flora confiable.

## Licencia

MIT — mira [LICENSE](LICENSE).
