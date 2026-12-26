/* F7, chapter 12: two levels that mix when the shape shifts, and the energy of one electron in the lower one; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("two-levels-that-help-each-other", (function () {
  var S = chbSpace, W = 400, H = 290;
  function root(v, q) { return Math.sqrt(v.gap * v.gap + v.mix * v.mix * q * q); }

  function note(x, y, text, t, fill) { return { z: 95, svg: '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle"' + (fill ? ' style="fill:' + fill + '"' : "") + ">" + text + "</text>" }; }
  function plot(x, y, X, Y, names, t) {                         // two axes in the picture: x and y are the ends in the picture, X and Y the ends of the scales
    function p(a, b) { return [x[0] + (x[1] - x[0]) * (a - X[0]) / (X[1] - X[0]), y[0] + (y[1] - y[0]) * (b - Y[0]) / (Y[1] - Y[0])]; }
    function at(q) { return t.f2(q[0]) + " " + t.f2(q[1]); }
    var o = p(X[0], 0), u = p(X[1], 0), l = p(0, Y[0]), h = p(0, Y[1]);
    p.pieces = [{ z: -60, svg: '<path d="M' + at(o) + "L" + at(u) + "M" + at([u[0] - 6, u[1] - 3.5]) + "L" + at(u) + "L" + at([u[0] - 6, u[1] + 3.5]) + "M" + at(l) + "L" + at(h) + "M" + at([h[0] - 3.5, h[1] + 6]) + "L" + at(h) + "L" + at([h[0] + 3.5, h[1] + 6]) + '" fill="none" stroke="#64748B" stroke-width="1.3"/>' },
      note(u[0] - 3, u[1] + 17, names[0], t), note(h[0] + 13, h[1] + 7, names[1], t)];
    p.curve = function (f, look) {                              // the curve of f, where it lies between the ends of the scales
      var d = "", pen = false, i, a, b;
      for (i = 0; i <= 160; i++) {
        a = X[0] + (X[1] - X[0]) * i / 160;
        b = f(a);
        if (b < Y[0] || b > Y[1]) { pen = false; continue; }
        d += (pen ? "L" : "M") + at(p(a, b));
        pen = true;
      }
      return { z: -50, svg: '<path d="' + (d || "M" + at(p(0, 0))) + '" fill="none" ' + look + "/>" };
    };
    p.dot = function (a, b, r, look) { var q = p(a, Math.max(Y[0], Math.min(Y[1], b))); return { z: -40, svg: '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="' + r + '" ' + look + "/>" }; };
    return p;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "q" },
    model: function (v) {
      var s = Math.round(1e9 * (1 - v.mix * v.mix / v.gap)) / 1e9 + 0;
      return { spring: s, place: s < 0 ? Math.sqrt(v.mix * v.mix - v.gap * v.gap / (v.mix * v.mix)) : 0, energy: v.q * v.q / 2 - root(v, v.q), say: s === 0 ? "flat" : s > 0 ? "valley" : "top" };
    },
    draw: function (v, m, t) {
      var a = plot([12, 182], [270, 24], [-2.2, 2.2], [-3.9, 3.9], ["<tspan font-style='italic'>q</tspan>", ""], t), p = plot([212, 385], [270, 24], [-2.2, 2.2], [-2.4, 1.2], ["<tspan font-style='italic'>q</tspan>", "<tspan font-style='italic'>E</tspan>"], t);
      var dot = 'fill="#BE123C" stroke="#fff" stroke-width="1.5"', pieces = a.pieces.concat(p.pieces, [
        a.curve(function (q) { return root(v, q); }, 'stroke="#94A3B8" stroke-width="2.4"'), a.curve(function (q) { return -root(v, q); }, 'stroke="#B45309" stroke-width="2.4"'),
        p.curve(function (q) { return q * q / 2 - root(v, q); }, 'stroke="#1D4ED8" stroke-width="2.8"'), a.dot(v.q, -root(v, v.q), 6, dot), p.dot(v.q, v.q * v.q / 2 - root(v, v.q), 6, dot)]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
