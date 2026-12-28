/* I3, chapter 9: the share of RMgX for a constant, as three bars and as a point on the curve. See figure.yaml. */
chbFigure("share-of-rmgx", (function () {
  var W = 480, H = 300, BASE = 236, HIGH = 180, LEFT = 262, WIDE = 200, OWN = "#475569", GROUP = "#94A3B8", HALOGEN = "#15803D", LINE = "#1D4ED8";
  function share(power) { return 100 / (1 + 2 * Math.sqrt(Math.pow(10, power))); }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (style || "") + '">' + s + "</text>"; }
  function sub(s) { return s.replace("2", '<tspan dy="4" font-size="80%">2</tspan>').replace("</tspan>Mg", '</tspan><tspan dy="-4">Mg</tspan>'); }
  function px(power) { return LEFT + WIDE * (power + 4) / 6; }
  function py(s) { return BASE - HIGH * s / 100; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(v.power);
      return { constant: Math.pow(10, v.power), own: s, other: (100 - s) / 2, say: s >= 75 ? "label" : s > 60 ? "between" : s >= 40 ? "half" : "few" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = [];
      [["RMgX", m.own, OWN], ["R2Mg", m.other, GROUP], ["MgX2", m.other, HALOGEN]].forEach(function (b, i) {
        var x = 24 + 62 * i, h = HIGH * b[1] / 100;
        out.push('<rect x="' + x + '" y="' + t.f2(BASE - h) + '" width="44" height="' + t.f2(h) + '" style="fill:' + b[2] + ';fill-opacity:0.6;stroke:' + b[2] + ';stroke-width:1.5"/>');
        out.push(word(x + 22, t.f2(BASE - h - 8), Math.round(b[1]) + " %"), word(x + 22, BASE + 20, sub(b[0])));
      });
      out.push('<line class="axis" x1="14" y1="' + BASE + '" x2="202" y2="' + BASE + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + BASE + '" x2="' + (LEFT + WIDE) + '" y2="' + BASE + '"/>', '<line class="axis" x1="' + LEFT + '" y1="' + py(100) + '" x2="' + LEFT +
        '" y2="' + BASE + '"/>');
      [0, 50, 100].forEach(function (s) { out.push(word(LEFT - 7, py(s) + 5, String(s), "end")); });
      [[-4, "0.0001"], [-2, "0.01"], [0, "1"], [2, "100"]].forEach(function (p) {
        out.push('<line class="axis" x1="' + t.f2(px(p[0])) + '" y1="' + BASE + '" x2="' + t.f2(px(p[0])) + '" y2="' + (BASE + 5) + '"/>', word(t.f2(px(p[0])), BASE + 20, p[1]));
      });
      out.push(word(LEFT + WIDE / 2, BASE + 44, vi ? "hằng số K" : "constant K"), word(LEFT - 26, 32, vi ? "RMgX, phần trăm" : "RMgX, percent", "start"));
      out.push(word(113, BASE + 44, vi ? "phần của magnesium" : "share of the magnesium"));
      for (k = 0; k <= 60; k += 1) d.push((k ? "L" : "M") + t.f2(px(-4 + k / 10)) + " " + t.f2(py(share(-4 + k / 10))));
      out.push('<path d="' + d.join("") + '" style="fill:none;stroke:' + LINE + ';stroke-width:2.5"/>');
      out.push('<circle cx="' + t.f2(px(v.power)) + '" cy="' + t.f2(py(m.own)) + '" r="6" style="fill:' + LINE + ';stroke:' + LINE + '"/>');
      return decimals(out.join(""), t);
    },
  };
})());
