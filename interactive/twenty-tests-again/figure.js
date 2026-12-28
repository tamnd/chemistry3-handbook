/* E3, chapter 14: n foods without any effect, each tested once. The gap between the two groups comes from Gauss's curve, in units of
   its uncertainty, and outside of -1.96 to 1.96 it passes for real. */
chbFigure("twenty-tests-again", (function () {
  var W = 400, H = 220, X0 = 14, X1 = 388, MID = 104, SCALE = 25, TOP = 3.6, HIT = "#B3123A", CALM = "#0F766E";

  // Random numbers between 0 and 1 (mulberry32), the same ones for the same draw in each browser.
  function luck(seed) {
    var a = seed >>> 0;
    return function () {
      var t;
      a = (a + 0x6D2B79F5) >>> 0;
      t = Math.imul(a ^ (a >>> 15), a | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function gaps(n, draw) {
    var next = luck(7919 * draw + 7), all = [], i;
    for (i = 0; i < n; i++) all.push(Math.sqrt(-2 * Math.log(1 - next())) * Math.cos(2 * Math.PI * next()));
    return all;
  }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var hits = gaps(v.n, v.draw).filter(function (z) { return Math.abs(z) > 1.96; }).length;
      return { hits: hits, chance: 100 * (1 - Math.pow(0.95, v.n)), say: hits === 0 ? "none" : hits === 1 ? "one" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], step = (X1 - X0) / v.n;
      function Y(z) { return MID - SCALE * Math.max(-TOP, Math.min(TOP, z)); }
      out.push('<rect x="' + X0 + '" y="' + Y(1.96) + '" width="' + (X1 - X0) + '" height="' + (Y(-1.96) - Y(1.96)) + '" style="' + ink("fill", CALM) + ';opacity:0.14"/>');
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + MID + '" y2="' + MID + '"/>');
      gaps(v.n, v.draw).forEach(function (z, k) {
        var x = (X0 + step * (k + 0.5)).toFixed(1), hit = Math.abs(z) > 1.96, hex = hit ? HIT : CALM;
        out.push('<line x1="' + x + '" x2="' + x + '" y1="' + MID + '" y2="' + Y(z).toFixed(1) + '" stroke-width="1.4" style="' + ink("stroke", hex) + '"/>');
        out.push('<circle cx="' + x + '" cy="' + Y(z).toFixed(1) + '" r="' + (hit ? 4.2 : 2.8) + '" style="' + ink("fill", hex) + '"/>');
      });
      out.push('<text class="lab" x="' + X0 + '" y="213">' + v.n + (vi ? " món ăn" : v.n === 1 ? " food" : " foods") + (vi ? ", không món nào có tác dụng" : v.n === 1 ? ", no effect" : ", none has an effect") + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="213" text-anchor="end" style="' + ink("fill", m.hits ? HIT : CALM) + '">' + m.hits + (vi ? " tít báo" : m.hits === 1 ? " headline" : " headlines") + "</text>");
      return out.join("");
    },
  };
})());
