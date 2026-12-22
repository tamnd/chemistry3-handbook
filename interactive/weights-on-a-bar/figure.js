/* S13, chapter 4: a hundred atoms of chlorine as two heaps on a bar that is level when its foot stands at the mean. See
   figure.yaml. The colours are those of the chapter (figs/S13/_s13_04.py), mixed with the ink of the page so that they are light
   on a dark page. */
chbFigure("weights-on-a-bar", (function () {
  var W = 400, H = 190, LIGHT = "#0F6868", HEAVY = "#B45309", MEAN = "#7E22CE";
  var M1 = 34.96885, M2 = 36.96590, LOW = 34.59, HIGH = 37.34, X0 = 8, X1 = 392, TOP = 138, THICK = 7, BOX = 7, ROW = 7;

  function X(m) { return X0 + (X1 - X0) * (m - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function pile(n, m, hex) {
    var out = [], k;
    for (k = 0; k < n; k++) {
      out.push('<rect x="' + (X(m) + BOX * (k % ROW - ROW / 2)).toFixed(2) + '" y="' + (TOP - BOX * (Math.floor(k / ROW) + 1)).toFixed(2) +
        '" width="' + (BOX - 0.8) + '" height="' + (BOX - 0.8) + '"/>');
    }
    return '<g stroke-width="0.6" style="' + ink("stroke", hex) + ";" + ink("fill", hex) + ';fill-opacity:0.5">' + out.join("") + "</g>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mean = ((100 - v.n) * M1 + v.n * M2) / 100;
      return { mean: mean, light: 100 - v.n,
        say: v.n === 24 ? "start" : v.n === 50 ? "even" : v.n === 0 || v.n === 100 ? "one" : v.n < 50 ? "light" : "heavy" };
    },
    draw: function (v, m, t) {
      var out = [], x = X(m.mean), y = TOP + THICK, k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect class="ground" x="' + t.f2(X(34.64)) + '" y="' + TOP + '" width="' + t.f2(X(37.29) - X(34.64)) + '" height="' + THICK + '"/>');
      [[m.light, M1, LIGHT], [v.n, M2, HEAVY]].forEach(function (p) {
        if (!p[0]) return;
        k = TOP - BOX * Math.ceil(p[0] / ROW);
        out.push(pile(p[0], p[1], p[2]));
        out.push(text("lab", X(p[1]), k - 6, String(p[0])));
      });
      if (Math.abs(x - X(M1)) > 24) out.push(text("num", X(M1), y + 15, t.num(M1, 2)));
      if (Math.abs(x - X(M2)) > 24) out.push(text("num", X(M2), y + 15, t.num(M2, 2)));
      out.push('<polygon style="' + ink("fill", MEAN) + '" points="' + t.f2(x) + "," + y + " " + t.f2(x - 8) + "," + (y + 15) + " " + t.f2(x + 8) + "," + (y + 15) + '"/>');
      out.push(text("lab", x, y + 32, t.num(m.mean, 2) + " u"));
      return out.join("");
    },
  };
})());
