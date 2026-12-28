/* E4, Chapter 9: three grains in the beaker, their diameter against time, and the grains themselves. See figure.yaml. */
chbFigure("wea-a-grain-gets-smaller", (function () {
  var X0 = 48, X1 = 450, Y0 = 200, Y1 = 40, TOP = 500, GREY = "#6B7280", MARK = "#B45309";
  var MINERALS = [["andesine", 34158.989602886584, "#5B8DB8", "andesine", "andesine"], ["albite", 339529.7618737341, "#1E5B8A", "albite", "albite"], ["muscovite", 2802422.6515155276, "#7A7A52", "muscovite", "muscovite"]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function size(d0, life, time) { return Math.max(0, d0 - 1000 * time / life); }
  return {
    view: "0 0 476 350",
    model: function (v) {
      var a = size(v.d0, MINERALS[0][1], v.time), b = size(v.d0, MINERALS[1][1], v.time), c = size(v.d0, MINERALS[2][1], v.time);
      var gone = (a === 0 ? 1 : 0) + (b === 0 ? 1 : 0) + (c === 0 ? 1 : 0);
      return { andesine: a, albite: b, muscovite: c, say: v.time === 0 ? "start" : ["all-there", "first-gone", "two-gone", "all-gone"][gone] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="350"/>', k, y, px = X0 + (X1 - X0) * v.time / TOP;
      for (k = 0; k <= 2; k++) {
        y = Y0 - (Y0 - Y1) * k / 2;
        out += '<line x1="' + X0 + '" y1="' + f1(y) + '" x2="' + X1 + '" y2="' + f1(y) + '" stroke="' + GREY + '" stroke-opacity="0.35" stroke-width="1"/>' + text(X0 - 6, y + 4, t.num(v.d0 * k / 2, 2), 'text-anchor="end"');
      }
      for (k = 0; k <= 500; k += 100) out += text(X0 + (X1 - X0) * k / TOP, Y0 + 18, k, 'text-anchor="middle"');
      out += text(X0 - 30, 20, vi ? "đường kính, mm" : "diameter, mm") + text(X1, Y0 + 38, vi ? "nghìn năm" : "thousand years", 'text-anchor="end"');
      out += '<line x1="' + f1(px) + '" y1="' + Y0 + '" x2="' + f1(px) + '" y2="' + Y1 + '" stroke-width="1.2" stroke-dasharray="4 3" style="' + ink("stroke", MARK) + '"/>';
      MINERALS.forEach(function (q, i) {
        var end = Math.min(TOP, v.d0 * q[1] / 1000), last = size(v.d0, q[1], end), now = m[q[0]], cx = 90 + 148 * i, r = 32 * now / v.d0;
        out += '<line x1="' + X0 + '" y1="' + Y1 + '" x2="' + f1(X0 + (X1 - X0) * end / TOP) + '" y2="' + f1(Y0 - (Y0 - Y1) * last / v.d0) + '" stroke-width="2.6" style="' + ink("stroke", q[2]) + '"/>';
        out += '<circle cx="' + f1(px) + '" cy="' + f1(Y0 - (Y0 - Y1) * now / v.d0) + '" r="4.5" style="' + ink("fill", q[2]) + '"/>';
        out += '<circle cx="' + cx + '" cy="284" r="32" fill="none" stroke="' + GREY + '" stroke-opacity="0.6" stroke-dasharray="3 3" stroke-width="1"/>';
        if (r > 0) out += '<circle cx="' + cx + '" cy="284" r="' + f1(r) + '" fill-opacity="0.75" style="' + ink("fill", q[2]) + '"/>';
        out += text(cx, 338, vi ? q[4] : q[3], 'text-anchor="middle" style="' + ink("fill", q[2]) + '"');
      });
      return out;
    }
  };
})());
