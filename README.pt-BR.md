![demo](assets/demo.gif)

# ara1726 · Beach Tennis Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> Leia o vento antes que ele leia seu saque.

Planejador local de treinos de beach tennis, ajuste ao vento e posicionamento da dupla na quadra de areia.

## O que faz

- Estimativas de deriva, lançamento e deslocamento do alvo para vento contra, a favor e cruzado
- Blocos de sessão que sempre somam os minutos disponíveis
- Exercícios conforme foco (saque, rede, defesa, transição) e nível

- Trilingual interface (EN / PT / ES) with a visible selector, saved preference and English by default.
- Dark premium dashboard — sand court net — accent `#fb923c`.
- Python, standard library only, zero dependencies, fully offline.

## Exemplo real da demo

Entrada de exemplo (`exemplo/sessao.json`):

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

Saída da demo (offline, dados fictícios fixos):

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

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

```sh
make check
```

Os testes trilíngues verificam que os dicionários EN/PT/ES têm as mesmas chaves, que o seletor de idioma persiste em localStorage e que os três READMEs se linkam. O `make check` também confere o gráfico determinístico com diff.

## Privacidade

Tudo roda na sua máquina. O servidor escuta só em `127.0.0.1:17260`, usa apenas a biblioteca padrão, tem zero dependências, sem conta, sem nuvem e sem telemetria. Seus dados nunca saem do computador.

## Limites honestos

É um apoio de planejamento, não é orientação médica nem substitui treinador qualificado, arbitragem ou regras oficiais de competição. As estimativas são heurísticas simples e transparentes a partir dos números informados; amostras pequenas são sinalizadas em vez de disfarçadas de precisão. Pare e procure cuidado profissional se sentir dor.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
