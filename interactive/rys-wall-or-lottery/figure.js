/* P10, Chapter 5: what is left of alpha particles and of photons at one depth in water. The number of the depth is the same, the unit is not. See figure.yaml. */
chbFigure("rys-wall-or-lottery", (function () {
  var Y0 = 214, Y1 = 44, W = 180, TOP = 80, ALPHA = "#A16207", GAMMA = "#15803D", GREY = "#6B7280", MARK = "#B45309";
  var EDGE = [[0, 100], [41.6, 100], [42.4, 93], [43.1, 50], [43.8, 7], [44.6, 0], [80, 0]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function alpha(x) {
    for (var k = 1; k < EDGE.length; k++) if (x <= EDGE[k][0]) return EDGE[k - 1][1] + (EDGE[k][1] - EDGE[k - 1][1]) * (x - EDGE[k - 1][0]) / (EDGE[k][0] - EDGE[k - 1][0]);
    return 0;
  }
  function photon(x) { return 100 * Math.exp(-0.08576 * x); }
  return {
    view: "0 0 476 270",
    model: function (v) {
      var a = alpha(v.depth);
      return { alpha: a, photon: photon(v.depth), one: 100 / photon(v.depth), say: v.depth === 0 ? "start" : a === 100 ? "before" : a > 0 ? "edge" : "behind" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="270"/>';
      function graph(x0, f, colour, unit, name, value) {
        var k, pts = [], s = "", px = x0 + W * v.depth / TOP, py = Y0 - (Y0 - Y1) * value / 100;
        for (k = 0; k <= 100; k += 50) s += '<line x1="' + x0 + '" y1="' + f1(Y0 - (Y0 - Y1) * k / 100) + '" x2="' + (x0 + W) + '" y2="' + f1(Y0 - (Y0 - Y1) * k / 100) + '" stroke="' + GREY + '" stroke-opacity="0.35" stroke-width="1"/>' + text(x0 - 6, Y0 - (Y0 - Y1) * k / 100 + 4, k, 'text-anchor="end"');
        for (k = 0; k <= 80; k += 20) s += text(x0 + W * k / TOP, Y0 + 18, k, 'text-anchor="middle"');
        for (k = 0; k <= 400; k++) pts.push(f1(x0 + W * k / 400) + "," + f1(Y0 - (Y0 - Y1) * f(TOP * k / 400) / 100));
        s += '<line x1="' + f1(px) + '" y1="' + Y0 + '" x2="' + f1(px) + '" y2="' + Y1 + '" stroke-width="1.2" stroke-dasharray="4 3" style="' + ink("stroke", MARK) + '"/>';
        s += '<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="2.4" style="' + ink("stroke", colour) + '"/>';
        s += '<circle cx="' + f1(px) + '" cy="' + f1(py) + '" r="5.5" style="' + ink("fill", MARK) + '"/>';
        return s + text(x0, 20, name, 'style="' + ink("fill", colour) + '"') + text(x0 + W, Y0 + 40, unit, 'text-anchor="end"');
      }
      out += graph(42, alpha, ALPHA, vi ? "độ sâu trong nước, µm" : "depth in water, µm", vi ? "hạt alpha còn lại, %" : "alpha particles left, %", m.alpha);
      return out + graph(284, photon, GAMMA, vi ? "độ sâu trong nước, cm" : "depth in water, cm", vi ? "photon còn lại, %" : "photons left, %", m.photon);
    }
  };
})());
