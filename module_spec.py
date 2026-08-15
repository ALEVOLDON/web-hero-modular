"""
Shared eurorack layout for panel textures and the Blender build.
All coordinates (u, v) match the physical CAD model (Fusion 360 & Blender 5.2):
- u: 0.0 (left edge) to 1.0 (right edge of module)
- v: 0.0 (bottom rail, Z=0.0m) to 1.0 (top rail, Z=0.1285m)
"""

MODULES = [
    {
        "id": "CLK",
        "title": "CLK",
        "model": "MG-CLK-10",
        "hp": 10,
        "accent": (0.20, 0.92, 0.72),
        "screen": {"kind": "steps", "u": 0.500, "v": 0.7471, "w": 0.7087, "h": 0.1401},
        "leds": [
            {"u": 0.16 + i * (0.68 / 7), "v": 0.865} for i in range(8)
        ],
        "knobs": [
            {"key": "RATE", "label": "TEMPO", "u": 0.2835, "v": 0.4047, "size": "med", "unit": "BPM"},
            {"key": "DIV", "label": "DIV", "u": 0.7165, "v": 0.4047, "size": "med", "unit": "/N"},
        ],
        "jacks": [
            # Row 2 (upper)
            {"label": "CLK", "u": 0.1378, "v": 0.2490, "type": "out"},
            {"label": "RST", "u": 0.3793, "v": 0.2490, "type": "in"},
            {"label": "TR", "u": 0.6207, "v": 0.2490, "type": "out"},
            {"label": "GT", "u": 0.8622, "v": 0.2490, "type": "out"},
            # Row 1 (lower)
            {"label": "/1", "u": 0.1378, "v": 0.1245, "type": "out"},
            {"label": "/2", "u": 0.3793, "v": 0.1245, "type": "out"},
            {"label": "/4", "u": 0.6207, "v": 0.1245, "type": "out"},
            {"label": "/8", "u": 0.8622, "v": 0.1245, "type": "out"},
        ],
    },
    {
        "id": "VCO",
        "title": "VCO",
        "model": "MG-VCO-08",
        "hp": 8,
        "accent": (1.00, 0.48, 0.10),
        "screen": {"kind": "wave", "u": 0.500, "v": 0.7626, "w": 0.6890, "h": 0.1401},
        "knobs": [
            {"key": "FREQ", "label": "FREQ", "u": 0.5000, "v": 0.4981, "size": "large", "unit": "Hz"},
            {"key": "FINE", "label": "FINE", "u": 0.2785, "v": 0.2957, "size": "med", "unit": "ct"},
            {"key": "SHP", "label": "SHAPE", "u": 0.7215, "v": 0.2957, "size": "med", "unit": "morph"},
        ],
        "jacks": [
            # Row 2 (upper)
            {"label": "1V/OCT", "u": 0.1722, "v": 0.1790, "type": "in"},
            {"label": "FM", "u": 0.5000, "v": 0.1790, "type": "in"},
            {"label": "PWM", "u": 0.8278, "v": 0.1790, "type": "in"},
            # Row 1 (lower)
            {"label": "SAW", "u": 0.1722, "v": 0.0856, "type": "out"},
            {"label": "SQR", "u": 0.5000, "v": 0.0856, "type": "out"},
            {"label": "OUT", "u": 0.8278, "v": 0.0856, "type": "out"},
        ],
    },
    {
        "id": "FLT",
        "title": "VCF",
        "model": "MG-VCF-08",
        "hp": 8,
        "accent": (0.25, 0.72, 1.00),
        "knobs": [
            {"key": "CUT", "label": "CUTOFF", "u": 0.5000, "v": 0.6070, "size": "large", "unit": "kHz"},
            {"key": "RES", "label": "RES", "u": 0.2785, "v": 0.3424, "size": "med", "unit": "Q"},
            {"key": "DRV", "label": "DRIVE", "u": 0.7215, "v": 0.3424, "size": "med", "unit": "sat"},
        ],
        "jacks": [
            # Row 2 (upper)
            {"label": "IN", "u": 0.2539, "v": 0.1868, "type": "in"},
            {"label": "FM", "u": 0.7461, "v": 0.1868, "type": "in"},
            # Row 1 (lower)
            {"label": "Q-CV", "u": 0.2539, "v": 0.0934, "type": "in"},
            {"label": "OUT", "u": 0.7461, "v": 0.0934, "type": "out"},
        ],
    },
    {
        "id": "ENV",
        "title": "ENV",
        "model": "MG-ENV-08",
        "hp": 8,
        "accent": (0.95, 0.22, 0.55),
        "knobs": [
            {"key": "A", "label": "ATTACK", "u": 0.2785, "v": 0.6381, "size": "med", "unit": "ms"},
            {"key": "D", "label": "DECAY", "u": 0.7215, "v": 0.6381, "size": "med", "unit": "ms"},
            {"key": "S", "label": "SUSTAIN", "u": 0.2785, "v": 0.3735, "size": "med", "unit": "%"},
            {"key": "R", "label": "RELEASE", "u": 0.7215, "v": 0.3735, "size": "med", "unit": "ms"},
        ],
        "jacks": [
            # Row 2 (upper)
            {"label": "GATE", "u": 0.2539, "v": 0.1868, "type": "in"},
            {"label": "TRIG", "u": 0.7461, "v": 0.1868, "type": "in"},
            # Row 1 (lower)
            {"label": "INV", "u": 0.2539, "v": 0.0934, "type": "out"},
            {"label": "OUT", "u": 0.7461, "v": 0.0934, "type": "out"},
        ],
    },
    {
        "id": "LFO",
        "title": "LFO",
        "model": "MG-LFO-06",
        "hp": 6,
        "accent": (0.75, 0.35, 1.00),
        "leds": [
            {"u": 0.5000, "v": 0.7938}
        ],
        "knobs": [
            {"key": "RATE", "label": "RATE", "u": 0.5000, "v": 0.6226, "size": "med", "unit": "Hz"},
            {"key": "SHP", "label": "SHAPE", "u": 0.5000, "v": 0.3580, "size": "med", "unit": "wave"},
        ],
        "jacks": [
            {"label": "SYNC", "u": 0.5000, "v": 0.2179, "type": "in"},
            {"label": "TRI", "u": 0.2703, "v": 0.1089, "type": "out"},
            {"label": "SQR", "u": 0.7297, "v": 0.1089, "type": "out"},
        ],
    },
    {
        "id": "RND",
        "title": "S&H",
        "model": "MG-RND-08",
        "hp": 8,
        "accent": (0.95, 0.85, 0.15),
        "leds": [
            {"u": 0.5000, "v": 0.4400}
        ],
        "knobs": [
            {"key": "RATE", "label": "RATE", "u": 0.2785, "v": 0.5837, "size": "med", "unit": "Hz"},
            {"key": "SPR", "label": "SPREAD", "u": 0.7215, "v": 0.5837, "size": "med", "unit": "slew"},
        ],
        "jacks": [
            # Row 2 (upper)
            {"label": "CLK", "u": 0.2215, "v": 0.2490, "type": "in"},
            {"label": "IN", "u": 0.7785, "v": 0.2490, "type": "in"},
            # Row 1 (lower)
            {"label": "NOISE", "u": 0.2215, "v": 0.1245, "type": "out"},
            {"label": "OUT", "u": 0.7785, "v": 0.1245, "type": "out"},
        ],
    },
    {
        "id": "MIX",
        "title": "MIX",
        "model": "MG-MIX-08",
        "hp": 8,
        "accent": (0.35, 1.00, 0.45),
        "knobs": [
            {"key": "LVL", "label": "MASTER", "u": 0.5000, "v": 0.7315, "size": "large", "unit": "dB"},
        ],
        "faders": [
            {"label": "1", "u": 0.1599, "v_top": 0.5292, "v_bot": 0.2802},
            {"label": "2", "u": 0.3866, "v_top": 0.5292, "v_bot": 0.2802},
            {"label": "3", "u": 0.6134, "v_top": 0.5292, "v_bot": 0.2802},
            {"label": "4", "u": 0.8401, "v_top": 0.5292, "v_bot": 0.2802},
        ],
        "jacks": [
            {"label": "1", "u": 0.1599, "v": 0.1167, "type": "in"},
            {"label": "2", "u": 0.3866, "v": 0.1167, "type": "in"},
            {"label": "3", "u": 0.6134, "v": 0.1167, "type": "in"},
            {"label": "OUT", "u": 0.8401, "v": 0.1167, "type": "out"},
        ],
    },
    {
        "id": "VIS",
        "title": "VIS",
        "model": "MG-VIS-10",
        "hp": 10,
        "accent": (0.20, 0.85, 1.00),
        "screen": {"kind": "spec", "u": 0.500, "v": 0.6848, "w": 0.7480, "h": 0.2023},
        "knobs": [
            {"key": "GAIN", "label": "GAIN", "u": 0.2835, "v": 0.2957, "size": "med", "unit": "x"},
            {"key": "SMOOTH", "label": "SMOOTH", "u": 0.7165, "v": 0.2957, "size": "med", "unit": "ms"},
        ],
        "jacks": [
            {"label": "IN L", "u": 0.2638, "v": 0.1167, "type": "in"},
            {"label": "IN R", "u": 0.7362, "v": 0.1167, "type": "in"},
        ],
    },
]

HP_TOTAL = sum(m["hp"] for m in MODULES)

ROUTES = [
    ("CLK", 0, "VCO", 0, 0.18, 0, 0.0062),
    ("CLK", 2, "ENV", 0, 0.13, 2, 0.0054),
    ("CLK", 1, "RND", 0, 0.22, 1, 0.0068),
    ("VCO", 5, "FLT", 0, 0.11, 3, 0.0072),
    ("ENV", 3, "FLT", 1, 0.16, 5, 0.0050),
    ("LFO", 1, "VCO", 1, 0.24, 6, 0.0058),
    ("RND", 3, "VCO", 0, 0.20, 7, 0.0060),
    ("FLT", 3, "MIX", 2, 0.15, 4, 0.0070),
    ("MIX", 3, "VIS", 0, 0.26, 0, 0.0076),
    ("LFO", 2, "VIS", 1, 0.19, 1, 0.0052),
    ("CLK", 3, "MIX", 0, 0.21, 2, 0.0048),
]

CABLE_COLORS = [
    (0.15, 0.75, 0.95),  # 0: Cyan
    (1.00, 0.45, 0.08),  # 1: Amber
    (0.85, 0.15, 0.55),  # 2: Magenta
    (0.20, 0.90, 0.45),  # 3: Neon Green
    (0.95, 0.85, 0.15),  # 4: Yellow
    (0.40, 0.35, 1.00),  # 5: Electric Purple
    (0.95, 0.25, 0.20),  # 6: Coral Red
    (0.10, 0.85, 0.80),  # 7: Teal
]
