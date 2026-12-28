/* P9, chapter 2: the map of an excited molecule, drawn in six steps. Heights are drawn and not to scale. See figure.yaml. */
chbFigure("map-drawn-step-by-step", (function () {
  var W = 480, H = 320, S0 = 290, S1 = 150, S2 = 66, T1 = 196, INK = "#475569", HUE = { light: "#6D28D9", glow: "#1D4ED8", heat: "#6B7280", spin: "#B45309" };
  var SAY = ["ground", "levels", "rungs", "photon", "cooling", "ways"], STATES = [1, 4, 4, 4, 4, 4], ARROWS = [0, 0, 0, 1, 3, 6];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function bar(x0, x1, y, hex, wide) { return '<line x1="' + x0 + '" y1="' + y + '" x2="' + x1 + '" y2="' + y + '" style="' + ink("stroke", hex) + ";stroke-width:" + wide + '"/>'; }
  function word(x, y, s, side, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (hex ? ink("fill", hex) : "") + '">' + s + "</text>"; }
  function head(x, y, dx, dy, hex) {                              // the head of an arrow with its point at (x, y)
    var a = [x - 9 * dx, y - 9 * dy];
    return '<polygon points="' + [[x, y], [a[0] - 5 * dy, a[1] + 5 * dx], [a[0] + 5 * dy, a[1] - 5 * dx]].map(function (p) { return p.join(","); }).join(" ") + '" style="' + ink("fill", hex) + '"/>';
  }
  function straight(x, a, b, hex) {
    var s = b > a ? 1 : -1;
    return '<line x1="' + x + '" y1="' + a + '" x2="' + x + '" y2="' + (b - 8 * s) + '" style="' + ink("stroke", hex) + ';stroke-width:3"/>' + head(x, b, 0, s, hex);
  }
  function wave(t, x, y, long, down, turns) {                     // a wavy arrow to the right or down
    var pts = [], k, u, v;
    for (k = 0; k <= 80; k += 1) {
      u = (long - 9) * k / 80;
      v = 4 * Math.sin(2 * Math.PI * turns * k / 80);
      pts.push(down ? t.f2(x + v) + "," + t.f2(y + u) : t.f2(x + u) + "," + t.f2(y + v));
    }
    return '<polyline points="' + pts.join(" ") + '" style="fill:none;stroke-width:2;' + ink("stroke", HUE.heat) + '"/>' + (down ? head(x, y + long, 0, 1, HUE.heat) : head(x + long, y, 1, 0, HUE.heat));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var k = Math.round(v.step) - 1; return { states: STATES[k], arrows: ARROWS[k], say: SAY[k] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.step), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += bar(52, 336, S0, INK, 4) + word(44, S0 + 5, "S\u2080", "end");
      if (n >= 2) {
        out += bar(52, 336, S1, INK, 4) + word(44, S1 + 5, "S\u2081", "end") + bar(52, 146, S2, INK, 4) + word(44, S2 + 5, "S\u2082", "end");
        out += bar(398, 472, T1, HUE.spin, 4) + word(390, T1 + 5, "T\u2081", "end", HUE.spin) + word(435, T1 + 24, vi ? "spin kh\u00e1c" : "other spin", "middle", HUE.spin);
      }
      if (n >= 3) {
        [12, 23, 33].forEach(function (d) { out += bar(52, 336, S0 - d, INK, 1.1) + bar(52, 146, S2 - d, INK, 1.1); });
        [12, 23].forEach(function (d) { out += bar(52, 336, S1 - d, INK, 1.1); });
        [36, 48, 60, 72, 84].forEach(function (d) { out += bar(178, 336, S1 - d, INK, 1.1); });
        [12, 23, 34, 46].forEach(function (d) { out += bar(398, 472, T1 - d, HUE.spin, 1.1); });
      }
      if (n >= 4) out += straight(82, S0, S2, HUE.light) + word(92, 232, vi ? "\u00e1nh s\u00e1ng v\u00e0o" : "light goes in", "start", HUE.light);
      if (n >= 5) {
        out += wave(t, 146, S2, 34, false, 2) + word(186, 54, vi ? "s\u1ef1 chuy\u1ec3n n\u1ed9i" : "internal conversion", "start", HUE.heat);
        out += wave(t, 212, S2 + 4, S1 - S2 - 6, true, 5) + word(344, 104, vi ? "nhi\u1ec7t \u0111i ra" : "heat goes out", "start", HUE.heat);
        out += '<circle cx="262" cy="' + S1 + '" r="7" style="' + ink("fill", "#1F2328") + '"/>';
      }
      if (n >= 6) {
        out += straight(244, S1, S0 - 2, HUE.glow) + word(236, 218, vi ? "ph\u00e1t s\u00e1ng" : "glow", "end", HUE.glow);
        out += wave(t, 284, S1 + 2, S0 - S1 - 4, true, 8) + word(294, 218, vi ? "nhi\u1ec7t" : "heat", "start", HUE.heat);
        out += '<line x1="338" y1="' + S1 + '" x2="388" y2="' + S1 + '" style="' + ink("stroke", HUE.spin) + ';stroke-width:3;stroke-dasharray:8 5"/>' + head(396, S1, 1, 0, HUE.spin) + word(366, S1 - 10, "spin", "middle", HUE.spin);
      }
      return out;
    },
  };
})());
