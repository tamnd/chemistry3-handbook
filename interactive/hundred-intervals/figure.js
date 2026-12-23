/* F3, chapter 7: a hundred ranges "mean ± k standard uncertainties", each from N simulated readings of one bell. The average over
   all games is not simulated: it is the share of Student's curve outside -k to k. */
chbFigure("hundred-intervals", (function () {
  var W = 400, H = 220, X0 = 12, X1 = 392, MID = 96, SCALE = 24, TOP = 3.7, HIT = "#4C7391", MISS = "#B3471B";

  // Random numbers between 0 and 1 (mulberry32), the same ones for the same game in each browser.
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
  // The means and standard uncertainties of the hundred chemists. Each has ten readings in hand and uses the first n.
  function play(n, game) {
    var next = luck(7919 * game + 7), all = [], i, j, r, mean, sum;
    for (i = 0; i < 100; i++) {
      r = [];
      for (j = 0; j < 10; j++) r.push(Math.sqrt(-2 * Math.log(1 - next())) * Math.cos(2 * Math.PI * next()));
      r = r.slice(0, n);
      mean = r.reduce(function (a, b) { return a + b; }, 0) / n;
      sum = r.reduce(function (a, b) { return a + (b - mean) * (b - mean); }, 0);
      all.push([mean, Math.sqrt(sum / (n - 1) / n)]);
    }
    return all;
  }
  // The share of Student's curve with v degrees of freedom between -k and k, by the rule of Simpson after t = sqrt(v) tan(a).
  function held(k, v) {
    var end = Math.atan(k / Math.sqrt(v)), n = 400;
    function area(b) {
      var h = b / n, s = 0, i;
      for (i = 0; i <= n; i++) s += (i === 0 || i === n ? 1 : i % 2 ? 4 : 2) * Math.pow(Math.cos(i * h), v - 1);
      return s * h / 3;
    }
    return area(end) / area(Math.PI / 2);
  }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var miss = play(v.n, v.game).filter(function (r) { return Math.abs(r[0]) > v.k * r[1]; }).length;
      var average = 100 * (1 - held(v.k, v.n - 1));
      return { miss: miss, average: average, say: average > 6.5 ? "many" : average < 4 ? "wide" : "fair" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function Y(q) { return MID - SCALE * Math.max(-TOP, Math.min(TOP, q)); }
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + MID + '" y2="' + MID + '"/>');
      play(v.n, v.game).forEach(function (r, i) {
        var x = X0 + 2 + 3.8 * i, half = v.k * r[1], miss = Math.abs(r[0]) > half, colour = miss ? MISS : HIT;
        out.push('<line x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="' + Y(r[0] - half).toFixed(1) + '" y2="' + Y(r[0] + half).toFixed(1) +
          '" stroke-width="' + (miss ? 2.6 : 1.3) + '" style="' + ink("stroke", colour) + '"/>');
        out.push('<circle r="1.6" cx="' + x.toFixed(1) + '" cy="' + Y(r[0]).toFixed(1) + '" style="' + ink("fill", colour) + '"/>');
      });
      out.push('<text class="lab" x="' + X0 + '" y="' + (H - 10) + '">' + (vi ? "một trăm nhà hoá học" : "a hundred chemists") + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="' + (H - 10) + '" text-anchor="end" style="' + ink("fill", MISS) + '">' +
        m.miss + (vi ? " khoảng trượt giá trị đúng" : " miss the true value") + "</text>");
      return out.join("");
    },
  };
})());
