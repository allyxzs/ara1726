![demo](assets/demo.gif)

# ara1726 · Beach Tennis Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> Read the wind before it reads your toss.

Local planner for beach tennis drills, wind adjustment and pair positioning on the sand court.

## What it does

- Wind drift, toss and target-shift estimates for head, tail and cross winds
- Session blocks that always sum to your available minutes
- Drills matched to focus (serve, net, defense, transition) and level

- Trilingual interface (EN / PT / ES) with a visible selector, saved preference and English by default.
- Dark premium dashboard — sand court net — accent `#fb923c`.
- Python, standard library only, zero dependencies, fully offline.

## Real demo example

Example input (`exemplo/sessao.json`):

```json
{
  "windKmh": 18,
  "windDir": "crossLeft",
  "level": "intermediate",
  "focus": "net",
  "minutes": 60,
  "sun": "late"
}
```

Demo output (offline, fixed fictional data):

```text
{
  "readinessScore": 73,
  "windKmh": 18.0,
  "windDir": "crossLeft",
  "level": "intermediate",
  "focus": "net",
  "ballDriftM": 0.72,
  "tossAdjustCm": 19.8,
  "targetShiftM": 0.72,
  "serveRiskPct": 46,
  "netTimeSharePct": 62,
  "partnerSplitPct": 58,
  "totalMinutes": 60,
  "blocks": [
    {
      "block": "Warm-up and sand movement",
      "minutes": 9
    },
    {
      "block": "Technique block",
      "minutes": 18
    },
    {
      "block": "Net focus drills",
      "minutes": 21
    },
    {
      "block": "Match play with wind rules",
      "minutes": 12
    }
  ],
  "drills": [
    {
      "drill": "Smash-and-cover pairs at the tape",
      "minutes": 7,
      "intensity": 6.0
    },
    {
      "drill": "Fake-smash drop shots to the short sand",
      "minutes": 7,
      "intensity": 7.0
    },
    {
      "drill": "Net closing steps with partner calls",
      "minutes": 7,
      "intensity": 8.0
    }
  ],
  "recommendations": [
    "Crosswind from the left: aim targets upwind (left) and let the drift bring the ball in.",
    "Long shadows: watch the ball against the dark background on lobs.",
    "Split the court 58/42 and call every middle ball early."
  ]
}
```

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

```sh
./bin/ara1726 demo
./bin/ara1726 plan exemplo/sessao.json
./bin/ara1726 grafico assets/grafico.svg
./bin/ara1726 serve   # http://127.0.0.1:17260
```

## Local API

| Route | Description |
|---|---|
| `GET /` | Trilingual web interface |
| `GET /api/health` | `{"ok":true,"agente":"ara1726","porta":17260}` |
| `GET /api/demo` | Deterministic offline demo result |
| `POST /api/plan` | Main analysis, JSON in / JSON out |

## Tests

```sh
make check
```

Trilingual checks verify the EN/PT/ES dictionaries share the same keys, the language selector persists in localStorage, and the three READMEs link to each other. `make check` also diffs the deterministic chart.

## Privacy

Everything runs on your machine. The server binds only to `127.0.0.1:17260`, uses only the standard library, has zero dependencies, no account, no cloud and no telemetry. Your inputs never leave the computer.

## Honest limits

This is a planning aid, not medical advice and not a substitute for a qualified coach, referee or official competition rules. Estimates are simple transparent heuristics from the numbers you enter; small samples are flagged instead of dressed up as precision. Stop and seek professional care if you feel pain.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
