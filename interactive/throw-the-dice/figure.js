/* A1, chapter 13: analyses made with dice. Each has four errors from four bells, added with their signs. The bell drawn over the heap has the width of the squares. */
chbFigure("throw-the-dice", (function () {
  var W = 420, H = 264, X0 = 14, X1 = 406, Y0 = 212, Y1 = 40, N = [10, 100, 1000], BLUE = "#0369A1", RED = "#BE123C", BARS = 30;

  // Random numbers between 0 and 1 (mulberry32), the same ones for the same throw in each browser.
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
  function widths(v) { return [v.iodine, v.eye, v.glass, v.repeats]; }
  function add(u) { return u.reduce(function (s, a) { return s + a; }, 0); }
  function root(u) { return Math.sqrt(add(u.map(function (a) { return a * a; }))); }
  function play(v) {
    var next = luck(7919 * v.game + 13), u = widths(v), all = [], i;
    function error(s, w) { var r = Math.sqrt(-2 * Math.log(1 - next())); return s + w * r * Math.cos(2 * Math.PI * next()); }
    for (i = 0; i < N[v.throws - 1]; i++) all.push(u.reduce(error, 0));
    return all;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = play(v), u = widths(v), n = all.length, mean = add(all) / n, far = add(u), r = root(u);
      var heap = Math.sqrt(add(all.map(function (a) { return (a - mean) * (a - mean); })) / (n - 1)), kinds = u.filter(function (a) { return a > 0; }).length;
      return { squares: r, heap: heap, beyond: all.filter(function (a) { return Math.abs(a) > far; }).length,
        say: !kinds ? "none" : v.throws === 1 ? "few" : kinds === 1 ? "one" : v.throws === 3 ? "many" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], all = play(v), far = add(widths(v)), count = [], k, d = "", top, h;
      var end = [0.5, 1, 2, 3, 4, 6, 8].filter(function (e) { return e >= 3.4 * m.squares; })[0] || 8, step = 2 * end / BARS, tick = end > 4 ? 2 : end > 1 ? 1 : end / 2;
      function X(e) { return (X0 + X1) / 2 + (X1 - X0) / 2 * e / end; }
      function text(a, b, s, at, ink, kind) { out.push('<text class="' + (kind || "lab") + '" x="' + f2(a) + '" y="' + f2(b) + '" text-anchor="' + at + '"' + (ink ? ' style="fill:' + ink + '"' : "") + ">" + s + "</text>"); }
      for (k = 0; k < BARS; k++) count.push(0);
      all.forEach(function (a) { k = Math.floor((a + end) / step); if (k >= 0 && k < BARS) count[k]++; });
      h = m.squares > 0 ? all.length * step / m.squares / Math.sqrt(2 * Math.PI) : 0;
      top = Math.max(1.25 * h, Math.max.apply(null, count));
      function Y(n) { return Y0 - (Y0 - Y1) * n / top; }
      count.forEach(function (n, i) {
        if (n) out.push('<rect x="' + f2(X(-end + i * step)) + '" y="' + f2(Y(n)) + '" width="' + f2((X1 - X0) / BARS) + '" height="' + f2(Y0 - Y(n)) + '" fill="' + BLUE + '" fill-opacity="0.35" stroke="' + BLUE + '"/>');
      });
      if (h) {
        for (k = 0; k <= 140; k++) { h = -end + 2 * end * k / 140; d += (k ? "L" : "M") + f2(X(h)) + " " + f2(Y(all.length * step / m.squares / Math.sqrt(2 * Math.PI) * Math.exp(-h * h / 2 / m.squares / m.squares))); }
        out.push('<path fill="none" stroke="#1F2328" stroke-width="2.2" d="' + d + '"/>');
        [-1, 1].forEach(function (s) {
          if (far > end) return;
          out.push('<path fill="none" stroke="' + RED + '" stroke-width="1.6" stroke-dasharray="6 4" d="M' + f2(X(s * far)) + " " + (Y1 - 6) + "V" + Y0 + '"/>');
        });
        if (far <= end) text((X0 + X1) / 2, 20, (vi ? "tổng cộng thẳng: \u2212" : "straight sum: \u2212") + t.num(far, 1) + (vi ? " và +" : " and +") + t.num(far, 1), "middle", RED);
      }
      out.push('<path class="axis" d="M' + X0 + " " + Y0 + "H" + X1 + '"/>');
      for (k = -Math.floor(end / tick); k <= end / tick + 1e-9; k++) { out.push('<path class="tick" d="M' + f2(X(k * tick)) + " " + Y0 + 'v4"/>'); text(X(k * tick), Y0 + 16, t.num(k * tick, tick % 1 ? 2 : 0), Math.abs(k * tick) < end ? "middle" : k < 0 ? "start" : "end", "", "num"); }
      text((X0 + X1) / 2, H - 14, vi ? "sai lệch của kết quả, phần trăm" : "error of the result, in percent", "middle");
      return out.join("");
    },
  };
})());
