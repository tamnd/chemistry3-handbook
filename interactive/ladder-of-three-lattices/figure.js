/* M2, chapter 5: the lines of the three cubic lattices for an edge that the reader sets. See figure.yaml. */
chbFigure("ladder-of-three-lattices", (function () {
  var W = 440, H = 250, R = 154.06, X0 = 26, X1 = 424, HEX = ["#1D4ED8", "#B45309", "#0F6868"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function X(a) { return X0 + (X1 - X0) * (a - 20) / 80; }
  function angle(a, n) { var s = R * Math.sqrt(n) / (2 * a); return s < 1 ? 360 / Math.PI * Math.asin(s) : 999; }
  var SETS = [{}, {}, {}], h, k, l;
  for (h = 0; h < 8; h++) for (k = 0; k <= h; k++) for (l = 0; l <= k; l++) {
    var n = h * h + k * k + l * l;
    if (!n || n > 60) continue;
    SETS[0][n] = 1;
    if ((h + k + l) % 2 === 0) SETS[1][n] = 1;
    if (h % 2 === k % 2 && k % 2 === l % 2) SETS[2][n] = 1;
  }
  function shown(i, a) {
    return Object.keys(SETS[i]).map(Number).sort(function (p, q) { return p - q; }).filter(function (n) { var t = angle(a, n); return t >= 20 && t <= 100; });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { four: angle(v.a, 4), p: shown(0, v.a).length, i: shown(1, v.a).length, f: shown(2, v.a).length, say: v.a < 420 ? "small" : "large" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], names = t.lang === "vi" ? ["đơn giản (P)", "tâm khối (I)", "tâm mặt (F)"] : ["simple (P)", "body-centred (I)", "face-centred (F)"], i, s;
      for (i = 0; i < 3; i++) {
        var y = 76 + 72 * i, last = -99;
        out.push(word(X0, y - 53, names[i], "start"));
        out.push('<line x1="' + X0 + '" y1="' + y + '" x2="' + X1 + '" y2="' + y + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1"/>');
        shown(i, v.a).forEach(function (n) {
          var x = X(angle(v.a, n));
          out.push('<line x1="' + x.toFixed(1) + '" y1="' + y + '" x2="' + x.toFixed(1) + '" y2="' + (y - 30) + '" style="stroke-width:2.2;' + ink("stroke", HEX[i]) + '"/>');
          if (x - last > 15) { out.push(word(x, y - 34, String(n), "middle", "num")); last = x; }
        });
      }
      for (s = 20; s <= 100; s += 20) out.push('<line x1="' + X(s) + '" y1="220" x2="' + X(s) + '" y2="225" style="stroke:var(--ink, #1a1a1a);stroke-width:1"/>', word(X(s), 238, s + "°", "middle", "num"));
      return out.join("");
    }
  };
})());
