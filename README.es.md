![demo](assets/demo.gif)

# ara1726 · Beach Tennis Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> Lee el viento antes de que lea tu saque.

Planificador local de entrenamientos de tenis playa, ajuste al viento y posicionamiento de la pareja en la cancha de arena.

## Qué hace

- Estimaciones de deriva, lanzamiento y desplazamiento del objetivo con viento en contra, a favor y cruzado
- Bloques de sesión que siempre suman los minutos disponibles
- Ejercicios según enfoque (saque, red, defensa, transición) y nivel

- Trilingual interface (EN / PT / ES) with a visible selector, saved preference and English by default.
- Dark premium dashboard — sand court net — accent `#fb923c`.
- Python, standard library only, zero dependencies, fully offline.

## Ejemplo real de la demo

Entrada de ejemplo (`exemplo/sessao.json`):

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

Salida de la demo (sin conexión, datos ficticios fijos):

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

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
./bin/ara1726 demo
./bin/ara1726 plan exemplo/sessao.json
./bin/ara1726 grafico assets/grafico.svg
./bin/ara1726 serve   # http://127.0.0.1:17260
```

## API local

| Route | Description |
|---|---|
| `GET /` | Trilingual web interface |
| `GET /api/health` | `{"ok":true,"agente":"ara1726","porta":17260}` |
| `GET /api/demo` | Deterministic offline demo result |
| `POST /api/plan` | Main analysis, JSON in / JSON out |

## Pruebas

```sh
make check
```

Las pruebas trilingües verifican que los diccionarios EN/PT/ES comparten las mismas claves, que el selector de idioma persiste en localStorage y que los tres README se enlazan. `make check` también compara el gráfico determinista con diff.

## Privacidad

Todo se ejecuta en tu máquina. El servidor escucha solo en `127.0.0.1:17260`, usa solo la biblioteca estándar, tiene cero dependencias, sin cuenta, sin nube y sin telemetría. Tus datos nunca salen de la computadora.

## Límites honestos

Es un apoyo de planificación, no es consejo médico ni sustituye a un entrenador cualificado, al arbitraje o a las reglas oficiales de competición. Las estimaciones son heurísticas simples y transparentes desde los números ingresados; las muestras pequeñas se señalan en vez de disfrazarse de precisión. Detente y busca atención profesional si sientes dolor.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
