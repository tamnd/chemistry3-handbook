/* S2, chapter 8: a plate of ice falls through three parts of the air. In each part the child chooses much water or less water, and all six
   arms grow alike. The rule is grown() of figs/S2/_s2_08.py: much water gives a long thin piece with two branches, less water gives a short wide
   piece. It is a rule for a picture and no law of nature: the cold changes the shape too. 150 units for one unit of the drawing. */
chbFigure("grow-an-arm", (function () {
  var W = 640, H = 480, CX = 420, CY = 240, U = 150, DARK = "#7FB4DC", LIGHT = "#CFE8F5";

  function ways(v) { return [Math.round(v.first), Math.round(v.second), Math.round(v.third)]; }

  function grown(w) {
    var r = 0.28, out = [];
    w.forEach(function (much) {
      var step = much ? 0.32 : 0.13;
      out.push({ from: r - 0.05, to: r + step, wide: much ? 0.1 : 0.3, branch: much ? 0.3 : 0 });
      r += step;
    });
    return out;
  }

  function line(p, q, wide, color) {
    return '<path d="M' + p[0].toFixed(1) + " " + p[1].toFixed(1) + "L" + q[0].toFixed(1) + " " + q[1].toFixed(1) + '" stroke="' + color +
      '" stroke-width="' + (U * wide).toFixed(1) + '" stroke-linecap="round" fill="none"/>';
  }

  function star(w, more, color) {
    var s = "", k, a, at = function (r, t) { return [CX + U * r * Math.cos(t), CY - U * r * Math.sin(t)]; };
    for (k = 0; k < 6; k += 1) {
      a = Math.PI * (0.5 + k / 3);
      grown(w).forEach(function (g) {
        s += line(at(g.from, a), at(g.to, a), g.wide + more, color);
        if (!g.branch) return;
        [-1, 1].forEach(function (side) {
          var p = at(g.to - 0.12, a), t = a + side * Math.PI / 3;
          s += line(p, [p[0] + U * g.branch * Math.cos(t), p[1] - U * g.branch * Math.sin(t)], 0.08 + more, color);
        });
      });
    }
    return s;
  }

  function plate(x, y, r) {
    var p = [], k;
    for (k = 0; k < 6; k += 1) p.push((x + r * Math.cos(Math.PI * (0.5 + k / 3))).toFixed(1) + " " + (y - r * Math.sin(Math.PI * (0.5 + k / 3))).toFixed(1));
    return '<path d="M' + p.join("L") + 'Z" fill="#FFFFFF" stroke="#4F9FC4" stroke-width="3"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = ways(v), n = w[0] + w[1] + w[2], g = grown(w);
      return { long: g[2].to, branches: 12 * n, say: n === 0 ? "wide" : n === 3 ? "long" : "mixed" };
    },
    draw: function (v) {
      var w = ways(v), s = '<rect x="2" y="2" width="636" height="476" rx="12" fill="#F4FAFD" stroke="#C9B99C" stroke-width="2"/>', k, y;
      for (k = 0; k < 3; k += 1) {
        y = 82 + 124 * k;
        s += '<rect x="30" y="' + y + '" width="150" height="116" rx="8" fill="' + (w[k] ? DARK : LIGHT) + '" stroke="#4F9FC4" stroke-width="2"/>';
        s += '<path d="M105 ' + (y + 20) + "V" + (y + 78) + '" stroke="#24406B" stroke-width="5" fill="none"/><path d="M93 ' + (y + 74) + "H117L105 " + (y + 98) + 'Z" fill="#24406B"/>';
      }
      s += plate(105, 46, 27);
      s += star(w, 0.05, "#4F9FC4") + star(w, 0, "#FFFFFF");
      return s + plate(CX, CY, 0.28 * U);
    },
  };
})());
