/* M1, chapter 3: a mixture of chains of 10,000 and of 100,000 g/mol, and both averages of it. */
chbFigure("mix-two-samples", (function () {
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", X0 = 74, X1 = 524, Y0 = 236, Y1 = 40;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x1, y1, x2, y2, hex, wide, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function words(x, y, s, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function path(points, hex, wide, dash) { return '<path fill="none" d="M' + points.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join("L") + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function disc(x, y) { return '<circle r="5" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" ' + ink("fill", BLUE) + "/>"; }
  function diamond(x, y) { return '<path class="bg" stroke-width="2" d="M' + (x - 6).toFixed(1) + " " + y.toFixed(1) + 'l6 -6l6 6l-6 6z" ' + ink("stroke", ORANGE) + "/>"; }
  function number(v, vi) { return String(Math.round(v / 100) * 100).replace(/(\d)(?=(\d{3})+$)/g, vi ? "$1\u202f" : "$1,"); }
  function mn(p) { return 1 / (p / 100 / 10000 + (1 - p / 100) / 100000); }
  function mw(p) { return p / 100 * 10000 + (1 - p / 100) * 100000; }
  function x(p) { return X0 + (X1 - X0) * p / 100; }
  function y(m) { return Y0 - (Y0 - Y1) * m / 105000; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      var p = v.short, a = mn(p), b = mw(p);
      return { mn: a, mw: b, d: b / a, say: p === 0 ? "start" : p === 100 ? "end" : p <= 15 ? "first" : p <= 85 ? "wide" : "narrow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], a = [], b = [], p, k;
      for (k = 0; k <= 5; k++) {
        out.push(line(X0, y(20000 * k), X1, y(20000 * k), GREY, 0.4));
        out.push(words(X0 - 8, y(20000 * k) + 4, k ? 20 * k + (vi ? "\u202f000" : ",000") : "0", "end"));
        out.push(line(x(20 * k), Y0, x(20 * k), Y0 + 5, GREY, 1.2));
        out.push(words(x(20 * k), Y0 + 19, String(20 * k), "middle"));
      }
      out.push(line(X0, Y0, X1, Y0, GREY, 1.4), line(X0, Y0, X0, Y1, GREY, 1.4));
      out.push(words(14, 22, vi ? "khối lượng mol trung bình, g/mol" : "average molar mass in g/mol", "start"));
      out.push(words(X1, 280, vi ? "mạch ngắn, phần trăm khối lượng" : "short chains, percent of the mass", "end"));
      for (p = 0; p <= v.short; p++) { a.push([x(p), y(mn(p))]); b.push([x(p), y(mw(p))]); }
      if (v.short) { out.push(path(b, ORANGE, 2.4), path(a, BLUE, 2.4)); }
      out.push(line(x(v.short), Y0, x(v.short), y(m.mw), GREY, 1, true), diamond(x(v.short), y(m.mw)), disc(x(v.short), y(m.mn)));
      k = v.short >= 66 ? "end" : "start"; p = v.short >= 66 ? -12 : 12;
      out.push(words(v.short >= 66 ? X1 : x(v.short) + p, v.short >= 66 ? y(mw(66)) - 6 : y(m.mw) - 6, (vi ? "theo khối lượng: " : "mass average: ") + number(m.mw, vi), k, true));
      if (v.short) { out.push(words(x(v.short) + p, y(m.mn) + (v.short >= 66 ? 16 : -8), (vi ? "theo số mạch: " : "number average: ") + number(m.mn, vi), k, true)); }
      return out.join("");
    }
  };
})());
