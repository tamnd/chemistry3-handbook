/* A2, chapter 2: the measured mass 166.0623 with a net around it. A formula outside the net is struck out. The still twin is
   figs/A2/a2-02-ppm-net.py. */
chbFigure("net-slider", (function () {
  var MASS = 166.0623, X0 = 30, X1 = 510, A = 166.04, B = 166.09, AXIS = 118, TOP = 30, MARK = "#B45309", GREY = "#6B7280", INK = "#1a1a1a", ACCENT = "#0F6868";
  // the ion masses of the formulas of C, H, N up to 4 and O up to 8 with a whole or a half D of 0 or more
  var LIST = [[166.04132, "C12H6O"], [166.04585, "C3H8N3O5"], [166.04719, "C5H10O6"], [166.04853, "C6H6N4O2"], [166.04987, "C8H8NO3"],
    [166.05255, "C11H6N2"], [166.05842, "C4H10N2O5"], [166.0611, "C7H8N3O2"], [166.06245, "C9H10O3"], [166.06512, "C12H8N"], [166.06966, "C3H10N4O4"],
    [166.071, "C5H12NO5"], [166.07368, "C8H10N2O2"], [166.0777, "C13H10"], [166.08223, "C4H12N3O4"], [166.08358, "C6H14O5"], [166.08491, "C7H10N4O"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function px(m) { return X0 + (X1 - X0) * (m - A) / (B - A); }
  function low(f) { return f.replace(/\d/g, function (d) { return "₀₁₂₃₄₅₆₇₈₉"[d]; }); }
  function inside(p, net) { return Math.abs(MASS - p[0]) / p[0] * 1e6 <= net; }
  function line(x, y, x2, y2, hex, wide, more) {
    return "<line " + (more || "") + ' x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + "/>";
  }
  function text(x, y, words, hex, side, more) {
    return '<text class="lab" font-size="12" ' + (more || "") + ' text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" ' + ink("fill", hex) + ">" + words + "</text>";
  }

  return {
    view: "0 0 540 280",
    model: function (v) {
      var n = LIST.filter(function (p) { return inside(p, v.net); }).length;
      return { half: MASS * v.net * 1e-6, n: n, say: n > 1 ? "more" : "one" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="280"/>'], k, a = px(MASS - m.half), b = px(MASS + m.half);
      out.push('<rect x="' + a.toFixed(1) + '" y="' + (TOP - 6) + '" width="' + (b - a).toFixed(1) + '" height="' + (AXIS - TOP + 6) + '" fill-opacity="0.16" stroke-width="1.2" stroke="none" ' + ink("fill", ACCENT) + "/>");
      LIST.forEach(function (p) { var on = inside(p, v.net); out.push(line(px(p[0]), AXIS, px(p[0]), TOP + 22, on ? INK : GREY, on ? 3 : 1.4, on ? "" : 'opacity="0.7"')); });
      out.push(line(px(MASS), AXIS, px(MASS), TOP - 6, MARK, 1.6, 'stroke-dasharray="4 3"'));
      out.push(text(px(MASS), TOP - 12, t.num(MASS, 4), MARK, "middle"));
      out.push(line(X0, AXIS, X1, AXIS, INK, 1.2));
      for (k = 0; k < 6; k++) {
        var u = A + 0.01 * k;
        out.push(line(px(u), AXIS, px(u), AXIS + 5, INK, 1.2), text(px(u), AXIS + 19, t.num(u, 2), INK, "middle"));
      }
      // the list below, from the small mass to the large one; a struck out name stays, grey and with a line through it
      LIST.forEach(function (p, i) {
        var on = inside(p, v.net), x = 65 + 82 * (i % 6), y = 180 + 34 * Math.floor(i / 6);
        out.push(text(x, y, low(p[1]), on ? INK : GREY, "middle", on ? 'font-weight="700"' : ""));
        if (!on) out.push(line(x - 36, y - 4, x + 36, y - 4, GREY, 1));
      });
      return out.join("");
    }
  };
})());
