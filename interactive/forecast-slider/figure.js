/* F6, chapter 9: the density of the gap under aluminium. You give the weight of indium and the volume of arsenic. The blue line goes
   through the column, the grey one through the row. Each line gives a density, and both together give the forecast. */
chbFigure("forecast-slider", (function () {
  var BLUE = "#1D4ED8", DARK = "#374151", AL = [27.4, 2.6], ZN = [65.2, 7.1], AS = 75, IN = 7.4, Y0 = 250;
  var X = { a: 120, gap: 230, b: 340, c: 450 };
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function Y(q) { return Y0 - 21 * (q - 8); }
  function sums(v) {
    var al = AL[0] / AL[1], ind = v.in / IN, zn = ZN[0] / ZN[1], col = (al + ind) / 2, row = zn + (v.as - zn) / 3;
    return { al: al, ind: ind, zn: zn, col: col, row: row, wcol: (AL[0] + v.in) / 2, wrow: ZN[0] + (AS - ZN[0]) / 3 };
  }

  return {
    view: "0 0 540 290",
    model: function (v) {
      var s = sums(v), a = s.wcol / s.col, b = s.wrow / s.row;
      return { wcol: s.wcol, col: a, row: b, both: (s.wcol + s.wrow) / (s.col + s.row), band: Math.abs(a - b),
        say: s.wcol < 65.2 ? "shout" : v.as >= 17 ? "antimony" : Math.abs(v.in - 113.4) < 1.1 && v.as < 14 ? "mended" : "other" };
    },
    draw: function (v, m, t) {
      var s = sums(v), out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], q;
      function text(x, y, words, side, c) { out.push('<text class="lab" style="font-size:12px" text-anchor="' + side + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      function line(x, y, x2, y2, faint) { out.push('<line class="line" style="stroke-width:1"' + (faint ? ' opacity="0.25"' : "") + ' x1="' + x + '" y1="' + t.f2(y) + '" x2="' + x2 + '" y2="' + t.f2(y2) + '"/>'); }
      for (q = 8; q <= 18; q += 2) { line(60, Y(q), 500, Y(q), q > 8); text(54, Y(q) + 4, String(q), "end"); }
      text(60, 26, "cm\u00b3", "end");
      line(X.gap, Y0, X.gap, 40, true);
      out.push('<rect x="' + (X.gap - 9) + '" y="' + t.f2(Y(Math.max(s.col, s.row))) + '" width="18" height="' + t.f2(21 * Math.abs(s.col - s.row)) + '" fill="' + BLUE + '" fill-opacity="0.2"/>');
      [[X.a, s.al, X.b, s.ind, BLUE], [X.a, s.zn, X.c, v.as, DARK]].forEach(function (l) {
        out.push('<line x1="' + l[0] + '" y1="' + t.f2(Y(l[1])) + '" x2="' + l[2] + '" y2="' + t.f2(Y(l[3])) + '" stroke-width="2.4" ' + ink("stroke", l[4]) + "/>");
        [[l[0], l[1]], [l[2], l[3]]].forEach(function (p) { out.push('<rect x="' + (p[0] - 5) + '" y="' + t.f2(Y(p[1]) - 5) + '" width="10" height="10" ' + ink("fill", l[4]) + "/>"); });
      });
      [[s.col, BLUE], [s.row, DARK]].forEach(function (p) { out.push('<circle cx="' + X.gap + '" cy="' + t.f2(Y(p[0])) + '" r="5.5" stroke-width="2" fill="#fff" ' + ink("stroke", p[1]) + "/>"); });
      text(X.a - 10, Y(s.al) - 2, "Al " + t.num(s.al, 1), "end");
      text(X.a - 10, Y(s.zn) + 10, "Zn " + t.num(s.zn, 1), "end");
      if (s.ind > s.zn + (v.as - s.zn) * 2 / 3) text(X.b + 6, Y(s.ind) - 10, "In " + t.num(s.ind, 1), "end");
      else text(X.b + 10, Y(s.ind) + 16, "In " + t.num(s.ind, 1), "start");
      text(X.c + 9, Y(v.as) + 4, "As " + t.num(v.as, 1), "start");
      text(X.gap, Y0 + 18, "?", "middle");
      return out.join("");
    }
  };
})());
