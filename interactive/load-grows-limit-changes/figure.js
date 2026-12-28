/* M3, chapter 5: the mass of a full round pole, 0.50 m long, that may bend by 10 mm and must not yield. Stiffness: m ~ F^(1/2), strength: m ~ F^(2/3). Metals from data/M3/map-of-solids. */
chbFigure("load-grows-limit-changes", (function () {
  var W = 440, H = 290, L = 54, R = 420, TOP = 32, FOOT = 240, LONG = 0.5, SAG = 0.01, BLUE = "#1D4ED8", RED = "#BE123C",
    /* density in kg/m3, modulus and yield strength in Pa: steel 1025, aluminium alloy 6061-T6, magnesium alloy AZ31B-H24, titanium alloy Ti-6Al-4V */
    METALS = [[7860, 200e9, 248e6], [2710, 68.3e9, 248e6], [1770, 44.8e9, 200e6], [4430, 110e9, 827e6]];

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function stiff(q, f) { return 1000 * q[0] * Math.PI * LONG * Math.sqrt(4 * f * Math.pow(LONG, 3) / (48 * SAG * q[1] * Math.PI)); }
  function strong(q, f) { return 1000 * q[0] * Math.PI * LONG * Math.pow(f * LONG / (Math.PI * q[2]), 2 / 3); }
  function px(f) { return L + (R - L) * (Math.log10(f) - 1) / 3; }
  function py(m) { return FOOT - (FOOT - TOP) * (Math.log10(m) - 1) / 3; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = Math.pow(10, v.power), q = METALS[v.metal - 1], a = stiff(q, f), b = strong(q, f);
      return { load: f, stiff: a, strong: b, mass: Math.max(a, b), say: a > b ? "stiffness" : "strength" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], q = METALS[v.metal - 1], k, x, y, turn, f;
      function line(fn, a, b, hex, wide) {
        return '<line x1="' + t.f2(px(a)) + '" y1="' + t.f2(py(fn(q, a))) + '" x2="' + t.f2(px(b)) + '" y2="' + t.f2(py(fn(q, b))) + '" style="' + ink("stroke", hex) + ";stroke-width:" + wide + '"/>';
      }
      for (k = 1; k <= 4; k++) {
        y = t.f2(py(Math.pow(10, k)));
        x = t.f2(px(Math.pow(10, k)));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/><line class="grid" x1="' + x + '" y1="' + TOP + '" x2="' + x + '" y2="' + FOOT + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(Math.pow(10, k)) + 4) + '" text-anchor="end">' + ["10", "100", "1000", vi ? "10 000" : "10,000"][k - 1] + "</text>");
        out.push('<text class="num" x="' + (k < 4 ? x : R + 16) + '" y="' + (FOOT + 16) + '" text-anchor="' + (k < 4 ? "middle" : "end") + '">' + ["10", "100", "1000", vi ? "10 000" : "10,000"][k - 1] + "</text>");
      }
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "khối lượng, g" : "mass, g") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "tải trọng, N" : "load, N") + "</text>");
      /* The load at which the two limits change places. */
      turn = Math.PI * Math.pow(q[2], 4) * Math.pow(LONG, 5) / (1728 * Math.pow(q[1] * SAG, 3));
      f = Math.min(turn, 1e4);
      out.push(line(stiff, 10, 1e4, BLUE, 1.1) + line(strong, 10, 1e4, RED, 1.1) + line(stiff, 10, f, BLUE, 3));
      if (turn < 1e4) { out.push(line(strong, turn, 1e4, RED, 3)); }
      out.push('<line class="ref" x1="' + t.f2(px(m.load)) + '" y1="' + t.f2(py(m.mass)) + '" x2="' + t.f2(px(m.load)) + '" y2="' + FOOT + '"/>');
      out.push('<circle class="dot-a" r="5.5" cx="' + t.f2(px(m.load)) + '" cy="' + t.f2(py(m.mass)) + '"/>');
      out.push('<text class="lab" x="66" y="52" text-anchor="start" style="' + ink("fill", BLUE) + '">' + (vi ? "xanh: độ cứng" : "blue: stiffness") + "</text>");
      out.push('<text class="lab" x="66" y="70" text-anchor="start" style="' + ink("fill", RED) + '">' + (vi ? "đỏ: độ bền" : "red: strength") + "</text>");
      return out.join("");
    },
  };
})());
