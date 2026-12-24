/* O2, chapter 5: acid and alcohol give ester and water. The reader chooses the parts of alcohol for one part of acid and the equilibrium constant, and the
   figure solves x * x = K (1 - x)(n - x). The still twin is figs/O2/o2-05-push-the-ester.py. */
chbFigure("push-the-ester", (function () {
  var W = 460, H = 250, X0 = 40, X1 = 250, Y0 = 200, Y1 = 34, GREEN = "#0F6868", BLUE = "#1D4ED8", GREY = "#6B7280", BROWN = "#B45309";
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, hex, at, c) {
    return '<text class="' + (c || "lab") + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function ester(n, k) { var b = k * (1 + n); return 2 * k * n / (b + Math.sqrt(b * b - 4 * (k - 1) * k * n)); }
  function px(n) { return X0 + (X1 - X0) * n / 20; }
  function py(v) { return Y0 - (Y0 - Y1) * v; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = ester(v.n, v.k);
      return { x: x, acid: 1 - x, alcohol: v.n - x, use: x / v.n, say: v.n < 1 ? "few" : x > 0.95 ? "nearly" : x < 0.5 ? "less" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = "", i, top, unit;
      [0, 0.5, 1].forEach(function (y) {
        out.push('<line class="axis" stroke-width="0.6" x1="' + X0 + '" y1="' + f1(py(y)) + '" x2="' + X1 + '" y2="' + f1(py(y)) + '"/>', text(X0 - 6, py(y) + 4, t.num(y, y === 0.5 ? 1 : 0), null, "end", "num"));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      [0, 5, 10, 15, 20].forEach(function (n) { out.push(text(px(n), Y0 + 16, t.num(n, 0), null, "middle", "num")); });
      out.push(text(X0 + 4, 18, vi ? "phần acid thành ester" : "share of ester", null, "start"), text(px(10), Y0 + 36, vi ? "số phần alcohol cho một phần acid" : "parts of alcohol for one part of acid"));
      for (i = 0; i <= 200; i++) d += (i ? "L" : "M") + f1(px(i / 10)) + " " + f1(py(ester(i / 10, v.k)));
      out.push('<path fill="none" stroke-width="2" d="' + d + '" ' + ink("stroke", GREEN) + "/>");
      out.push('<line stroke-width="1" stroke-dasharray="4 4" x1="' + f1(px(v.n)) + '" y1="' + Y0 + '" x2="' + f1(px(v.n)) + '" y2="' + f1(py(m.x)) + '" ' + ink("stroke", GREY) + "/>");
      out.push('<circle r="5.5" cx="' + f1(px(v.n)) + '" cy="' + f1(py(m.x)) + '" ' + ink("fill", GREEN) + "/>");
      top = Math.max(1, m.alcohol);
      unit = 130 / top;                                                    // the tallest block has always the same height
      out.push(text(366, 18, vi ? "trong hỗn hợp lúc cuối" : "in the mixture at the end"));
      [["acid", m.acid, BLUE], ["alcohol", m.alcohol, GREY], ["ester", m.x, GREEN], [vi ? "nước" : "water", m.x, BROWN]].forEach(function (r, j) {
        var x = 280 + 44 * j, h = Math.max(1, unit * r[1]);
        out.push('<rect x="' + x + '" y="' + f1(Y0 - h) + '" width="34" height="' + f1(h) + '" ' + ink("fill", r[2]) + "/>");
        out.push(text(x + 17, Y0 - h - 6, t.num(r[1], 2), null, "middle", "num"), text(x + 17, Y0 + (j % 2 ? 32 : 17), r[0], r[2]));
      });
      return out.join("");
    },
  };
})());
