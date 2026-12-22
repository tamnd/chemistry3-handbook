/* P2, chapter 1: the five amounts of the glass as bars, for one extent. The colours are those of figs/P2/_p2_01.py,
   mixed with the ink of the page so that they are light on a dark page. */
chbFigure("extent-slider", (function () {
  var W = 420, H = 256, ZERO = 184, UP = 1.28, LOW = -32, STEP = 78, X0 = 36, WIDE = 44;
  var SODA = 84.006, ACID = 192.123, GAS = 44.009;                                       // g/mol
  var BARS = [
    { en: "soda", vi: "soda", hex: "#B45309", nu: -3 }, { en: "acid", vi: "acid", hex: "#3F7D20", nu: -1 },
    { en: "CO₂", vi: "CO₂", hex: "#1D4ED8", nu: 3 }, { en: "water", vi: "nước", hex: "#4C7391", nu: 3 },
    { en: "citrate", vi: "citrate", hex: "#86198F", nu: 1 },
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "xi" },
    model: function (v) {
      var a = 1000 * v.soda / SODA / 3, b = 1000 * v.acid / ACID, max = Math.min(a, b);
      var say = v.xi === 0 ? "start" : v.xi > max ? "beyond" : v.xi + 1 > max ? (a < b ? "soda" : "acid") : "runs";
      return { max: max, gas: 3 * v.xi * GAS / 1000, n0: [3 * a, b, 0, 0, 0], say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      for (i = 0; i <= 120; i += 40) {
        out.push('<line class="' + (i ? "grid" : "axis") + '" x1="30" y1="' + t.f2(ZERO - UP * i) + '" x2="' + (W - 4) + '" y2="' + t.f2(ZERO - UP * i) + '"/>');
        out.push('<text class="num" x="25" y="' + t.f2(ZERO - UP * i + 3.5) + '" text-anchor="end">' + i + "</text>");
      }
      out.push('<text class="lab" x="4" y="14" text-anchor="start"><tspan class="it">n</tspan> (mmol)</text>');
      BARS.forEach(function (b, j) {
        var n = m.n0[j] + b.nu * v.xi, x = X0 + STEP * j, mid = x + WIDE / 2, low = n < 0, drawn = Math.max(n, LOW);
        var top = low ? ZERO : ZERO - UP * drawn, tall = Math.abs(UP * drawn), name = t.lang === "vi" ? b.vi : b.en;
        if (Math.abs(n) > 1e-9) {
          out.push('<rect x="' + x + '" y="' + t.f2(top) + '" width="' + WIDE + '" height="' + t.f2(tall) + '" fill-opacity="' + (low ? 0 : 0.5) +
            '" fill="' + b.hex + '"/><rect x="' + x + '" y="' + t.f2(top) + '" width="' + WIDE + '" height="' + t.f2(tall) + '" fill="none" stroke-width="1.3" ' +
            (low ? 'stroke-dasharray="4 3" ' : "") + ink("stroke", b.hex) + "/>");
        }
        out.push('<text x="' + mid + '" y="' + t.f2(low ? ZERO - 6 : top - 5) + '" font-size="12" text-anchor="middle" ' + ink("fill", b.hex) + ">" + t.num(n, 1) + "</text>");
        out.push('<text class="lab" x="' + mid + '" y="' + (H - 8) + '" text-anchor="middle">' + name + "</text>");
      });
      return out.join("");
    },
  };
})());
