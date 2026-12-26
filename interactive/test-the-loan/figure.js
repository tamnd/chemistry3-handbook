/* I1, chapter 2: the two tests of a formula, with a lattice that the reader makes weaker or stronger. See figure.yaml. */
chbFigure("test-the-loan", (function () {
  var W = 440, H = 270, UP = "#0284C7", MARK = "#0F6868", BAD = "#BE123C";
  // formula, height of its free ions, lattice on loan, height of its neighbours, their formulas
  var FORMS = [["NaCl₂", 4710.73, 2523.56, -411.15, "NaCl + ½ Cl₂"], ["KCl₂", 3106.04, 2255.44, -436.75, "KCl + ½ Cl₂"], ["MgCl₃", 9387.94, 5487.98, -641.32, "MgCl₂ + ½ Cl₂"], ["MgCl", 658.5, 787.38, -320.66, "½ Mg + ½ MgCl₂"], ["CaCl", 541.12, 717.88, -397.9, "½ Ca + ½ CaCl₂"], ["AlCl₂", 2265.96, 2523.56, -469.47, "⅓ Al + ⅔ AlCl₃"]];
  var X0 = 58, TOP = 18, FOOT = 250, HIGH = 4600, LOW = -1400;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function Y(e) { return TOP + (FOOT - TOP) * (HIGH - Math.max(LOW, Math.min(HIGH, e))) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = FORMS[v.who], lat = f[2] * v.part / 100, heat = f[1] - lat;
      return { lat: lat, heat: heat, gap: heat - f[3], say: heat > 0 ? "elements" : heat > f[3] ? "neighbours" : "stays" };
    },
    draw: function (v, m, t) {
      var f = FORMS[v.who], hex = m.say === "stays" ? MARK : BAD, y = Y(m.heat), low = Y(f[3]), i, x = 150;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (i = -1000; i <= 4000; i += 1000) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(i).toFixed(1) + '" x2="' + (W - 12) + '" y2="' + Y(i).toFixed(1) + '"/>');
        out.push(word(X0 - 6, Y(i) + 4, (i < 0 ? "−" : i ? "+" : "") + Math.abs(i), "end", "num"));
      }
      out.push(word(8, 12, "kJ/mol", "start", "num"));
      out.push('<line x1="' + X0 + '" y1="' + Y(0).toFixed(1) + '" x2="' + (W - 12) + '" y2="' + Y(0).toFixed(1) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:2"/>');
      out.push(word(W - 14, Y(0) - 6, t.lang === "vi" ? "các nguyên tố" : "elements", "end"));
      out.push('<line x1="300" y1="' + low.toFixed(1) + '" x2="' + (W - 12) + '" y2="' + low.toFixed(1) + '" style="stroke-width:2.4;stroke-dasharray:6 3;' + ink("stroke", MARK) + '"/>');
      out.push(word(W - 14, low + 15, f[4], "end"));
      out.push('<line x1="' + x + '" y1="' + Y(0).toFixed(1) + '" x2="' + x + '" y2="' + y.toFixed(1) + '" style="stroke-width:7;stroke-opacity:0.45;' + ink("stroke", m.heat > 0 ? BAD : UP) + '"/>');
      out.push('<line x1="' + (x - 42) + '" y1="' + y.toFixed(1) + '" x2="' + (x + 42) + '" y2="' + y.toFixed(1) + '" style="stroke-width:4;' + ink("stroke", hex) + '"/>');
      out.push(word(x + 50, y + (m.heat < 0 && y - Y(0) < 14 ? 17 : 4), f[0] + "  " + (m.heat < 0 ? "−" : "+") + t.num(Math.abs(m.heat), 0)));
      return out.join("");
    }
  };
})());
