/* T4, chapter 7: the voltage of a cell against its current, a model. U = 2.40 + j (0.10 + 0.017 d). The least is 2.19 V. */
chbFigure("volts-and-gap", (function () {
  var W = 440, H = 270, L = 46, R = 330, TOP = 34, FOOT = 216, LOW = 2, HIGH = 4, FARADAY = 96485.33212, M = 70.90, LEAST = 2.19,
    BLUE = "#2563A8", FIRE = "#B91C1C", GREY = "#64748B";

  function volts(j, d) { return 2.40 + j * (0.10 + 0.017 * d); }
  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function px(j) { return L + (R - L) * j / 8; }
  function py(u) { return FOOT - (FOOT - TOP) * (u - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = volts(v.current, v.gap);
      return {
        volts: u, energy: 2 * FARADAY * u / M / 3.6, made: v.current * 1000 * 86400 / (2 * FARADAY) * M / 1000, lost: 100 * (1 - LEAST / u),
        say: v.current < 3 ? "slow" : v.current > 6 ? "fast" : "middle",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, x = px(v.current), high;
      function say(text) { return vi ? text.replace(".", ",") : text; }
      for (k = 0; k <= 5; k++) {
        y = t.f2(py(2 + 0.4 * k));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(2 + 0.4 * k) + 4) + '" text-anchor="end">' + say((2 + 0.4 * k).toFixed(1)) + "</text>");
      }
      for (k = 0; k <= 8; k += 2) {
        out.push('<text class="num" x="' + t.f2(px(k)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + k + "</text>");
      }
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "điện áp, V" : "voltage, V") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "dòng điện, kA/m²" : "current, kA/m²") + "</text>");
      y = t.f2(py(LEAST));
      out.push('<line class="ref" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/>');
      out.push('<text class="num" x="' + (R - 4) + '" y="' + t.f2(py(LEAST) + 13) + '" text-anchor="end">' + (vi ? "ít nhất 2,19 V" : "the least, 2.19 V") + "</text>");
      if (v.gap > 0) {
        out.push('<line x1="' + L + '" y1="' + t.f2(py(2.4)) + '" x2="' + R + '" y2="' + t.f2(py(volts(8, 0))) + '" style="' + ink("stroke", GREY) + ';stroke-width:1.2"/>');
      }
      out.push('<line x1="' + L + '" y1="' + t.f2(py(2.4)) + '" x2="' + R + '" y2="' + t.f2(py(volts(8, v.gap))) + '" style="' + ink("stroke", BLUE) + ';stroke-width:2.4"/>');
      out.push('<line class="ref" x1="' + t.f2(x) + '" y1="' + t.f2(py(m.volts)) + '" x2="' + t.f2(x) + '" y2="' + FOOT + '"/>');
      out.push('<circle class="dot-a" r="5" cx="' + t.f2(x) + '" cy="' + t.f2(py(m.volts)) + '"/>');
      /* The column at the right: the electricity for one tonne, the part that nature asks for in blue. */
      high = 0.055 * m.energy;
      out.push('<rect x="368" y="' + t.f2(FOOT - high) + '" width="34" height="' + t.f2(high) + '" style="' + ink("fill", FIRE, 45) + '"/>');
      out.push('<rect x="368" y="' + t.f2(FOOT - high * LEAST / m.volts) + '" width="34" height="' + t.f2(high * LEAST / m.volts) + '" style="' + ink("fill", BLUE, 45) + '"/>');
      out.push('<text class="lab" x="385" y="' + t.f2(FOOT - high - 7) + '" text-anchor="middle">' + m.energy.toFixed(0) + "</text>");
      out.push('<text class="lab" x="385" y="' + (FOOT + 16) + '" text-anchor="middle">' + (vi ? "kWh cho" : "kWh for") + "</text>");
      out.push('<text class="lab" x="385" y="' + (FOOT + 32) + '" text-anchor="middle">' + (vi ? "1 t chlorine" : "1 t chlorine") + "</text>");
      return out.join("");
    },
  };
})());
