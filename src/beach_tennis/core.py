"""Beach tennis session planner core (pure, testable, offline)."""

DEMO = {"windKmh": 18, "windDir": "crossLeft", "level": "intermediate",
        "focus": "net", "minutes": 60, "sun": "late"}

DRILLS = {
    "serve": ["Toss-and-freeze serves into the wind window", "Target cones on the short cross",
              "Second-serve spin ladder, 10 balls per rung"],
    "net": ["Smash-and-cover pairs at the tape", "Fake-smash drop shots to the short sand",
            "Net closing steps with partner calls"],
    "defense": ["Deep lobs, recover to the split step", "Dig-to-counterattack from both corners",
                "Wind-reading returns off a high toss feed"],
    "transition": ["Serve, sprint, volley sequences", "Lob chase into an overhead reset",
                   "Broken-play points starting at the net"],
}
LEVEL_FACTOR = {"beginner": 0.8, "intermediate": 1.0, "advanced": 1.2}


def _num(data, key):
    v = data.get(key)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError(f"{key} must be a number")
    return float(v)


def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    wind = _num(data, "windKmh")
    minutes = int(_num(data, "minutes"))
    wind_dir = data.get("windDir")
    level = data.get("level")
    focus = data.get("focus")
    sun = data.get("sun")
    if not 0 <= wind <= 60:
        raise ValueError("windKmh must be between 0 and 60")
    if not 15 <= minutes <= 240:
        raise ValueError("minutes must be between 15 and 240")
    if wind_dir not in ("head", "tail", "crossLeft", "crossRight"):
        raise ValueError("windDir must be head, tail, crossLeft or crossRight")
    if level not in LEVEL_FACTOR:
        raise ValueError("level must be beginner, intermediate or advanced")
    if focus not in DRILLS:
        raise ValueError("focus must be serve, net, defense or transition")
    if sun not in ("morning", "midday", "late"):
        raise ValueError("sun must be morning, midday or late")

    cross = wind_dir in ("crossLeft", "crossRight")
    drift_m = round(wind * 0.04, 2) if cross else round(wind * 0.012, 2)
    toss_adjust_cm = round(wind * (1.6 if wind_dir == "head" else 0.9 if wind_dir == "tail" else 1.1), 1)
    target_shift_m = round(drift_m * (1 if wind_dir == "crossLeft" else -1 if wind_dir == "crossRight" else 0), 2)
    serve_risk = int(min(100, round(wind * 2.2 + (12 if wind_dir == "head" else 6 if cross else 0))))
    net_share = {"net": 0.62, "serve": 0.45, "defense": 0.34, "transition": 0.52}[focus]
    partner_split_pct = int(round(50 + (8 if cross else 0) + (5 if level == "advanced" else 0)))
    sun_note = {"morning": "Low sun: use a higher toss and sunglasses on the sun side.",
                "midday": "High sun and hot sand: shorten blocks, hydrate every changeover, sand socks help.",
                "late": "Long shadows: watch the ball against the dark background on lobs."}[sun]
    wind_note = {
        "head": "Into the wind: toss lower and in front, add spin, aim deeper targets.",
        "tail": "With the wind: take pace off, add topspin and aim shorter in the court.",
        "crossLeft": "Crosswind from the left: aim targets upwind (left) and let the drift bring the ball in.",
        "crossRight": "Crosswind from the right: aim targets upwind (right) and let the drift bring the ball in.",
    }[wind_dir]

    shares = [("Warm-up and sand movement", 0.15), ("Technique block", 0.30),
              (f"{focus.capitalize()} focus drills", 0.35), ("Match play with wind rules", 0.20)]
    blocks, used = [], 0
    for i, (label, share) in enumerate(shares):
        mins = minutes - used if i == len(shares) - 1 else max(3, round(minutes * share))
        used += mins
        blocks.append({"block": label, "minutes": mins})
    factor = LEVEL_FACTOR[level]
    drills = [{"drill": d, "minutes": max(4, round(blocks[2]["minutes"] / 3)),
               "intensity": round(min(10, (6 + i) * factor), 1)} for i, d in enumerate(DRILLS[focus])]
    readiness = int(max(5, min(100, round(88 - serve_risk * 0.45 + (6 if sun == "late" else 0)))))
    return {
        "readinessScore": readiness,
        "windKmh": wind, "windDir": wind_dir, "level": level, "focus": focus,
        "ballDriftM": drift_m, "tossAdjustCm": toss_adjust_cm, "targetShiftM": target_shift_m,
        "serveRiskPct": serve_risk, "netTimeSharePct": int(round(net_share * 100)),
        "partnerSplitPct": partner_split_pct, "totalMinutes": sum(b["minutes"] for b in blocks),
        "blocks": blocks, "drills": drills,
        "recommendations": [wind_note, sun_note,
                            f"Split the court {partner_split_pct}/{100 - partner_split_pct} and call every middle ball early."],
    }


def chart_bars():
    r = analyze(DEMO)
    return [("Wind km/h", r["windKmh"]), ("Drift x10 m", r["ballDriftM"] * 10),
            ("Serve risk %", r["serveRiskPct"]), ("Net share %", r["netTimeSharePct"]),
            ("Readiness", r["readinessScore"])]
