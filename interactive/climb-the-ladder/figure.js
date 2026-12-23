/* Q1, chapter 4: the square of the function of level n of a spring. s is the place in units of the turning point of a ball with the same energy, so the curve of the
   ball is 1/(pi sqrt(1 - s^2)) for every level. The recursion is that of `psi` in figs/Q1/_q1_04.py. */
chbFigure("climb-the-ladder", (function () {
  var W = 420, H = 246, X0 = 100, X1 = 410, Y0 = 208, HIGH = 1.75, EDGE = 2.1, PURPLE = "#6D28D9";

  function psi(n, q) {
    var a = 0, b = Math.pow(Math.PI, -0.25) * Math.exp(-q * q / 2), k, c;
    for (k = 0; k < n; k++) { c = Math.sqrt(2 / (k + 1)) * q * b - Math.sqrt(k / (k + 1)) * a; a = b; b = c; }
    return b;
  }
  function area(n, a, b) {                       // Simpson's rule for the chance between two places
    var k, all = 2000, h = (b - a) / all, sum = 0;
    for (k = 0; k <= all; k++) sum += Math.pow(psi(n, a + k * h), 2) * (k === 0 || k === all ? 1 : k % 2 ? 4 : 2);
    return sum * h / 3;
  }
  function X(s) { return X0 + (X1 - X0) * (s + EDGE) / (2 * EDGE); }
  function Y(p) { return Y0 - 180 * p / HIGH; }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var turn = Math.sqrt(2 * v.n + 1);
      return { hills: v.n + 1, middle: 200 * area(v.n, 0, turn / 2), beyond: 200 * area(v.n, turn, turn + 8),
        say: v.avg ? (v.n < 3 ? "few" : v.n < 9 ? "wider" : "same") : v.n === 0 ? "bottom" : v.n < 3 ? "low" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", turn = Math.sqrt(2 * v.n + 1), all = 1240, step = 2 * EDGE / all, p = [], out, k, s, at = [], y;
      out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (k = 0; k <= 30; k++) {
        y = Y0 - 6 * k;
        out.push('<path stroke="' + (k === v.n ? PURPLE : "#8A8F98") + '" stroke-width="' + (k === v.n ? 3 : 1) + '" d="M8 ' + y + 'h38"/>');
      }
      out.push(text("lab", 51, Y0 - 6 * v.n + 4, '<tspan font-style="italic">v</tspan> = ' + v.n, "start"), text("lab", 8, 224, vi ? "các mức" : "the ladder", "start"));
      for (k = 0; k <= all; k++) {
        s = -EDGE + k * step;
        p.push(turn * Math.pow(psi(v.n, turn * s), 2));
        at.push(t.f2(X(s)) + " " + t.f2(Y(p[k])));
      }
      out.push('<path fill="' + PURPLE + '" fill-opacity="0.2" stroke="none" d="M' + X0 + " " + Y0 + "L" + at.join("L") + "L" + X1 + " " + Y0 + 'Z"/>');
      out.push('<path fill="none" stroke="' + PURPLE + '" stroke-width="' + (v.avg && v.n > 2 ? 0.7 : 1.6) + '" d="M' + at.join("L") + '"/>');
      [-1, 1].forEach(function (e) { out.push('<path class="ref" d="M' + t.f2(X(e)) + " " + Y0 + 'V22"/>'); });
      out.push('<path class="axis" d="M' + X0 + " " + Y0 + "H" + X1 + '"/>');
      at = [];
      for (k = -100; k <= 100; k++) {
        s = 0.9832 * Math.sin(k * Math.PI / 200);
        at.push(t.f2(X(s)) + " " + t.f2(Y(1 / (Math.PI * Math.sqrt(1 - s * s)))));
      }
      out.push('<path fill="none" stroke="#6B7280" stroke-width="2" stroke-dasharray="5 3" d="M' + at.join("L") + '"/>');
      if (v.avg && v.n > 2) {                    // over one hill, which is pi/(turn^2 sqrt(1 - s^2)) wide; at the ends the last hill sets the width
        var sum = [0], total = function (x) { var i = (x + EDGE) / step, j = Math.max(0, Math.min(all - 1, Math.floor(i))); return sum[j] + (i - j) * (sum[j + 1] - sum[j]); };
        for (k = 0; k < all; k++) sum.push(sum[k] + (p[k] + p[k + 1]) / 2 * step);
        at = [];
        for (k = -330; k <= 330; k++) {
          s = k / 200;
          var wide = Math.min(2.6 * Math.pow(turn, -4 / 3), Math.PI / (turn * turn * Math.sqrt(Math.max(1e-9, 1 - s * s))));
          at.push(t.f2(X(s)) + " " + t.f2(Y((total(s + wide / 2) - total(s - wide / 2)) / wide)));
        }
        out.push('<path class="path" d="M' + at.join("L") + '"/>');
      }
      out.push(text("lab", X(-1), 224, vi ? "quay lại" : "turning point"), text("lab", X(1), 224, vi ? "quay lại" : "turning point"), text("lab", X(0), 224, vi ? "vị trí nghỉ" : "rest"));
      out.push(text("lab", X(0), 16, vi ? "nét đứt: quả cầu cùng năng lượng" : "dashed: a ball with the same energy"));
      return out.join("");
    },
  };
})());
