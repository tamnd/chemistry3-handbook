/* P7, chapter 7: a hill between the oxidized and the reduced form, tilted by a voltage. See figure.yaml. */
chbFigure("p7-tilt-the-hill", (function () {
  var OXIDIZED = "#B45309", REDUCED = "#86198F", METAL = "#57606B", WATER = "#1F6FB8", ELECTRON = "#0F6868", GREY = "#6B7280", INK = "#111827", B = 96485.33212 / (8.314462618 * 298.15);
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  /* left: the oxidized form with its electron in the metal. right: the reduced form. Heights in kJ/mol. The shape is a drawing. */
  function hill(left, top, at) {
    var out = [[0, left]], k, u;
    for (k = 0; k <= 40; k++) { u = k / 40; out.push([0.14 + u * (at - 0.14), left + (top - left) * (1 - Math.cos(Math.PI * u)) / 2]); }
    for (k = 1; k <= 40; k++) { u = k / 40; out.push([at + u * (0.86 - at), top * (1 + Math.cos(Math.PI * u)) / 2]); }
    out.push([1, 0]);
    return out;
  }
  function both(x, y1, y2) {
    return path([[x, y1], [x, y2]], INK, 1.2) + '<polygon points="' + way([[x, y2], [x - 3.5, y2 + 7], [x + 3.5, y2 + 7]]) + '" style="' + ink("fill", INK) + '"/><polygon points="' + way([[x, y1], [x - 3.5, y1 - 7], [x + 3.5, y1 - 7]]) + '" style="' + ink("fill", INK) + '"/>';
  }
  function sides(v) { var push = 96.48533212 * v.eta, top = 50 - (1 - v.a) * push; return { left: -push, top: top }; }
  return {
    view: "0 0 476 250",
    model: function (v) { var s = sides(v); return { ox: s.top - s.left, red: s.top, say: Math.abs(v.eta) < 0.001 ? "rest" : v.eta > 0 ? "plus" : "minus" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = sides(v), at = 0.32 + 0.36 * v.a, out;
      function put(p) { return [60 + 356 * p[0], 160 - 1.55 * p[1]]; }
      function y(e) { return put([0, e])[1]; }
      out = '<rect class="bg" x="0" y="0" width="476" height="250"/>' + (m.say === "rest" ? "" : path(hill(0, 50, at).map(put), GREY, 1.3, 'stroke-dasharray="5 4"')) +
        path([put([0.02, s.top]), put([at, s.top])], GREY, 1.1, 'stroke-dasharray="2 3"') + path([put([at, s.top]), put([0.98, s.top])], GREY, 1.1, 'stroke-dasharray="2 3"') +
        path(hill(s.left, s.top, at).map(put), INK, 2.4) + path([put([0, s.left]), put([0.14, s.left])], OXIDIZED, 5) + path([put([0.86, 0]), put([1, 0])], REDUCED, 5) +
        both(put([0.07, 0])[0], y(s.left) - 3, y(s.top)) + both(put([0.93, 0])[0], y(0) - 3, y(s.top)) +
        middle(85, y(s.top) - 6, t.num(m.ox, 1)) + middle(391, y(s.top) - 6, t.num(m.red, 1)) +
        text(60, 236, vi ? "dạng oxi hoá, electron trong kim loại" : "oxidized form, electron in the metal", "", OXIDIZED) + text(416, 236, vi ? "dạng khử" : "reduced form", 'text-anchor="end"', REDUCED);
      return out + text(6, 14, vi ? "năng lượng, kJ/mol" : "energy in kJ/mol");
    }
  };
})());
