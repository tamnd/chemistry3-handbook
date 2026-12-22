/* F3, chapter 12: a cloud that goes inland and rains. Each rain takes a fifth of the water that is left. The factor between
   vapour and water is the one for 5 degrees in the report of the U.S. Geological Survey; see figure.yaml. The colours are those
   of the chapter (figs/F3/_f3_12.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("rain-on-its-way", (function () {
  var W = 400, H = 210, LIGHT = "#4C7391", HEAVY = "#B3471B", KEEP = 0.8, VAPOUR = 0.9, MAX = 12;
  var STEP = 1 / (KEEP + (1 - KEEP) / VAPOUR), BASE = 124, ZERO = 146, SCALE = 0.2;

  function X(n) { return 31 + 28.8 * n; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function land(x) { return BASE - Math.max(0, x - 40) * 0.13; }
  function puff(x, y, s) {
    var out = [[-0.62, -0.32, 0.42], [0.05, -0.55, 0.62], [0.7, -0.32, 0.4]].map(function (p) {
      return '<circle cx="' + (x + s * p[0]).toFixed(1) + '" cy="' + (y + s * p[1]).toFixed(1) + '" r="' + (s * p[2]).toFixed(1) + '"/>';
    });
    out.push('<rect x="' + (x - 0.62 * s).toFixed(1) + '" y="' + (y - 0.4 * s).toFixed(1) + '" width="' + (1.32 * s).toFixed(1) + '" height="' + (0.5 * s).toFixed(1) + '"/>');
    return '<g style="' + ink("fill", "#9AA0A8") + '">' + out.join("") + "</g>";
  }
  function rain(n) { return 1000 * (Math.pow(STEP, n) - 1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { left: 100 * Math.pow(KEEP, v.n), cloud: 1000 * (VAPOUR * Math.pow(STEP, v.n) - 1), rain: rain(v.n),
        say: v.n === 0 ? "sea" : v.n < 4 ? "coast" : v.n < 8 ? "inland" : "far" };
    },
    draw: function (v, m, t) {
      var out = [], x = X(v.n), s = 24 * Math.cbrt(m.left / 100), k, a;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect style="' + ink("fill", LIGHT) + ';fill-opacity:0.45" x="0" y="' + BASE + '" width="40" height="10"/>');
      out.push('<polygon class="ground" points="40,' + BASE + " " + W + "," + land(W).toFixed(1) + " " + W + "," + (BASE + 10) + " 40," + (BASE + 10) + '"/>');
      out.push(puff(x, 38, s));
      if (v.n) {
        for (k = -2; k < 3; k++) {
          a = x + 5 * k;
          out.push('<line style="' + ink("stroke", LIGHT) + '" stroke-width="1.6" x1="' + a + '" y1="46" x2="' + (a - 3) + '" y2="62"/>');
        }
      }
      out.push('<line class="axis" x1="40" y1="' + ZERO + '" x2="' + W + '" y2="' + ZERO + '"/>');
      for (k = 1; k <= v.n; k++) {
        a = -rain(k) * SCALE;
        out.push('<rect style="' + ink("fill", HEAVY) + ";fill-opacity:" + (k === v.n ? 0.9 : 0.45) + '" x="' + (X(k) - 8) + '" y="' + ZERO + '" width="16" height="' + a.toFixed(1) + '"/>');
      }
      if (v.n) out.push(text("lab", x, ZERO + a + 13, t.num(m.rain, 0)));
      out.push(text("num", 4, ZERO + 4, "0 ‰", "start"));
      return out.join("");
    },
  };
})());
