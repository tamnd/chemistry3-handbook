/* F1, chapter 9: two levels with a coupling, against the gap between the orbitals. */
chbFigure("two-levels", (function () {
  var W = 420, H = 280, FIRST = "#2F6690", SECOND = "#B3471B", LOW = "#0F6868", HIGH = "#5B3E8C", X0 = 210, Y0 = 122, SX = 26, SY = 28;
  function half(g, b) { return Math.sqrt(g * g / 4 + b * b); }
  function share(g, b) {
    var r = half(g, b);
    return r < 1e-9 ? 0.5 : (1 + g / 2 / r) / 2;
  }
  function cut(d) { return Math.round(1e4 * d) / 1e4; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "gap" },
    model: function (v) {
      var s = share(v.gap, v.beta);
      return {
        split: cut(2 * half(v.gap, v.beta)), share: cut(100 * s),
        say: v.beta < 0.05 ? "cross" : Math.abs(v.gap) < 0.05 ? "half" : s > 0.93 || s < 0.07 ? "apart" : "mixed",
      };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, g, e, p, s = m.share / 100, vi = t.lang === "vi";
      var X = function (a) { return X0 + SX * a; }, Y = function (a) { return Y0 - SY * a; };
      var line = function (a, b, c, d, extra) {
        return '<line x1="' + t.f2(a) + '" y1="' + t.f2(b) + '" x2="' + t.f2(c) + '" y2="' + t.f2(d) + '" ' + extra + "/>";
      };
      var bar = function (x, y, w, h, colour) {
        return '<rect x="' + t.f2(x) + '" y="' + t.f2(y) + '" width="' + t.f2(w) + '" height="' + h + '" fill="' + colour + '"/>';
      };
      for (k = -6; k <= 6; k += 2) {
        out += line(X(k), 18, X(k), 226, 'class="grid"') + '<text class="num" x="' + X(k) + '" y="240" text-anchor="middle">' + (k < 0 ? "−" + -k : k) + "</text>";
      }
      out += line(X(-6), Y(3), X(6), Y(-3), 'stroke="' + FIRST + '" stroke-width="1.2" stroke-dasharray="5 4"') +
        line(X(-6), Y(-3), X(6), Y(3), 'stroke="' + SECOND + '" stroke-width="1.2" stroke-dasharray="5 4"');
      for (e = -1; e <= 1; e += 2) {
        for (p = "", k = 0; k <= 120; k++) {
          g = -6 + k / 10;
          p += (k ? "L" : "M") + t.f2(X(g)) + " " + t.f2(Y(e * half(g, v.beta)));
        }
        out += '<path d="' + p + '" fill="none" stroke="' + (e < 0 ? LOW : HIGH) + '" stroke-width="2.4"/>' +
          '<circle cx="' + t.f2(X(v.gap)) + '" cy="' + t.f2(Y(e * half(v.gap, v.beta))) + '" r="5" fill="' + (e < 0 ? LOW : HIGH) + '"/>';
      }
      out += line(X(v.gap), 18, X(v.gap), 226, 'class="line" stroke-dasharray="4 3"');
      out += '<text class="lab" x="10" y="14">' + (vi ? "năng lượng" : "energy") + "</text>" +
        '<text class="lab" x="374" y="' + Y(2.9) + '" style="fill:' + SECOND + '">2</text>' +
        '<text class="lab" x="374" y="' + Y(-3) + '" style="fill:' + FIRST + '">1</text>' +
        '<text class="lab" x="10" y="265">' + (vi ? "mức thấp:" : "lower level:") + "</text>" +
        bar(100, 253, 300 * s, 14, FIRST) + bar(100 + 300 * s, 253, 300 * (1 - s), 14, SECOND);
      return out;
    },
  };
})());
