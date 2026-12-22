/* F2, chapter 4: the same water in larger and larger cylinders; see figure.yaml. A dot is the allowed error as a share
   of the water. The colours are those of the chapter (figs/F2/_f2_04.py), mixed with the ink of the page. */
chbFigure("cylinder-too-large", (function () {
  var W = 400, H = 236, X0 = 92, X1 = 372, TOP = 30, ROW = 21, PUSH = "#B3471B", WATER = "#3B78A8";
  var SIZE = [5, 10, 25, 50, 100, 250, 500, 1000], LIMIT = [0.05, 0.08, 0.14, 0.20, 0.35, 0.65, 1.1, 2.0];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function X(p) { return X0 + (X1 - X0) * (Math.log10(p) + 1) / 3; }          // from 0.1 to 100 percent
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function first(want) {
    for (var i = 0; i < SIZE.length; i++) if (SIZE[i] >= want) return i;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = first(v.want);
      return { best: SIZE[i], small: 100 * LIMIT[i] / v.want, large: 200 / v.want, say: SIZE[i] === v.want ? "full" : "part" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", low = TOP + ROW * SIZE.length;
      [0.1, 1, 10, 100].forEach(function (p) {
        out.push('<line class="grid" x1="' + t.f2(X(p)) + '" y1="' + (TOP - 2) + '" x2="' + t.f2(X(p)) + '" y2="' + low + '"/>');
        out.push(text("num", X(p), low + 14, t.num(p, p < 1 ? 1 : 0)));
      });
      SIZE.forEach(function (s, i) {
        var y = TOP + ROW * i, p = 100 * LIMIT[i] / v.want, best = s === m.best;
        out.push(text(best ? "lab" : "num", X0 - 8, y + 13, s + " mL", "end"));
        if (s < v.want) {
          out.push(text("num", X0 + 6, y + 13, vi ? "quá nhỏ" : "too small", "start"));
          return;
        }
        out.push('<circle r="' + (best ? 5.4 : 4) + '" cx="' + t.f2(X(p)) + '" cy="' + (y + 9.5) + '" style="' + ink("fill", best ? WATER : PUSH) + '"/>');
        out.push(text("num", X(p) + 9, y + 13, t.num(p, p < 1 ? 2 : 1), "start"));
      });
      out.push('<path class="axis" d="M' + X0 + " " + (TOP - 2) + "V" + low + "H" + X1 + '"/>');
      out.push(text("lab", 8, 14, vi ? "ống đong" : "cylinder", "start"));
      out.push(text("lab", X1, 14, vi ? "sai số cho phép, theo % lượng nước" : "allowed error, in % of the water", "end"));
      return out.join("");
    },
  };
})());
