/* S14, chapter 11: a cube of atoms that the reader cuts smaller, open through the middle, and the share on its surface; the numbers
   are in figure.yaml. The still twin is figs/S14/s14-11-cut-the-cube.py. */
chbFigure("cut-the-cube", (function () {
  var W = 420, H = 290, DARK = "#0F6868", PALE = "#DCE7E7", MOST = 40;
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = Math.pow(v.n, 3), inside = Math.pow(v.n - 2, 3), share = 100 * (all - inside) / all;
      return { all: all, top: all - inside, share: share, wide: 0.25 * v.n, say: v.n === 2 ? "none" : share > 40 ? "many" : "few" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = v.n, a = 224 / Math.max(n, 5);
      var x0 = 124 - a * n / 2, y0 = 134 - a * n / 2, i, j;
      for (j = 0; j < n; j++) for (i = 0; i < n; i++) {
        var edge = i === 0 || j === 0 || i === n - 1 || j === n - 1;
        out.push('<circle cx="' + f2(x0 + a * (i + 0.5)) + '" cy="' + f2(y0 + a * (j + 0.5)) + '" r="' + f2(0.47 * a) + '" fill="' + (edge ? DARK : PALE) + '" stroke="#1F2328" stroke-width="0.5"/>');
      }
      out.push(text(124, 278, vi ? "lát cắt qua giữa, phóng to" : "a cut through the middle, enlarged"));
      // at the right the true size against the largest cube, and the share as a bar
      var side = 110, s = side * n / MOST;
      out.push('<rect x="284" y="20" width="' + side + '" height="' + side + '" fill="none" stroke="currentColor" stroke-dasharray="4 3"/>');
      out.push('<rect x="284" y="' + f2(20 + side - s) + '" width="' + f2(s) + '" height="' + f2(s) + '" fill="' + DARK + '"/>');
      out.push(text(339, 150, vi ? "cỡ của nó" : "its size"));
      out.push('<rect x="284" y="196" width="' + side + '" height="20" fill="' + PALE + '" stroke="currentColor"/>');
      out.push('<rect x="284" y="196" width="' + f2(side * m.share / 100) + '" height="20" fill="' + DARK + '"/>');
      out.push(text(339, 236, vi ? "phần ở bề mặt" : "share on the surface"));
      return out.join("");
    },
  };
})());
