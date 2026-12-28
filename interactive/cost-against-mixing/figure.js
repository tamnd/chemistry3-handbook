/* M2, chapter 9: cost and gain of empty places in a pure crystal of salt, from the cost of a pair of 2.12 eV alone. Above both lines, below their difference
   on a larger scale. The still twin is figs/M2/m2-09-cost-against-mixing.py. */
chbFigure("cost-against-mixing", (function () {
  var W = 440, H = 404, X = 54, U = 26, PAIR = 2.12 * 96.48533 * 1000, R = 8.314463, KB = 8.617333e-5;
  function cost(x) { return x * 1e-6 * PAIR; }
  function gain(x, t) { var u = x * 1e-6; return u <= 0 ? 0 : -2 * R * t * (u * Math.log(u) + (1 - u) * Math.log(1 - u)); }
  function low(t) { return 1e6 * Math.exp(-2.12 / (2 * KB * t)); }
  function top(y) { return 168 - 46 * y; }
  function bot(y) { return 318 - 200 * y; }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function line(f, y, ink) {
    var p = [], x, k;
    for (k = 0; k <= 140; k++) { x = k / 10; p.push((X + U * x).toFixed(1) + "," + y(f(x)).toFixed(1)); }
    return '<polyline fill="none" stroke-width="2.4" ' + ink + ' points="' + p.join(" ") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = cost(v.x), b = gain(v.x, v.t), best = low(v.t);
      return { cost: a, gain: b, sum: a - b, best: best, say: v.x === 0 ? "none" : v.x < 0.8 * best ? "few" : v.x <= 1.25 * best ? "low" : a <= b ? "many" : "loss" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      function seg(x0, y0, x1, y1, ink, w, dash) {
        return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + x1.toFixed(1) + '" y2="' + y1.toFixed(1) + '" stroke="' + ink + '" stroke-width="' + (w || 1) + '"' + (dash ? ' stroke-dasharray="4 4"' : "") + "/>";
      }
      function word(x, y, s, a, extra) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (a || "start") + '" ' + (extra || "") + ">" + s + "</text>"; }
      function num(s) { return vi ? s.replace(".", ",") : s; }
      function dot(y, hex) { return '<circle cx="' + (X + U * v.x).toFixed(1) + '" cy="' + y.toFixed(1) + '" r="5" ' + mix("fill", hex) + "/>"; }
      for (k = 0; k <= 3; k++) out += seg(X, top(k), X + 14 * U, top(k), "#9CA3AF", k ? 0.4 : 1) + word(X - 8, top(k) + 4, k, "end");
      [-0.2, -0.1, 0, 0.1, 0.2, 0.3].forEach(function (b) { out += seg(X, bot(b), X + 14 * U, bot(b), "#9CA3AF", b ? 0.4 : 1) + word(X - 8, bot(b) + 4, num(b === 0 ? "0" : b.toFixed(1)).replace("-", "\u2212"), "end"); });
      for (k = 0; k <= 14; k += 2) out += word(X + U * k, 376, k, "middle");
      out += word(X, 18, vi ? "J cho một mol muối" : "J for one mole of salt") + word(X, 236, vi ? "chi phí trừ phần lợi" : "cost minus gain") + word(X + 14 * U, 397, vi ? "số nút trống trong một triệu nút" : "empty places in a million", "end");
      out += line(cost, top, mix("stroke", "#BE123C")) + line(function (x) { return gain(x, v.t); }, top, mix("stroke", "#0F6868"));
      out += line(function (x) { return cost(x) - gain(x, v.t); }, bot, 'stroke="currentColor"');
      out += word(X + 14 * U, 150, vi ? "chi phí" : "cost", "end", mix("fill", "#BE123C")) + word(X + 60, 66, vi ? "phần lợi do trộn" : "gain from mixing", "start", mix("fill", "#0F6868"));
      out += seg(X + U * v.x, 30, X + U * v.x, 358, "#9CA3AF", 1, true) + dot(top(m.cost), "#BE123C") + dot(top(m.gain), "#0F6868") + dot(bot(m.sum), "#B45309");
      return out;
    },
  };
})());
