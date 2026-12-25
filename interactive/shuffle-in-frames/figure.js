/* P6, chapter 7: 100 cards HH and 100 cards DD. In each step two cards are drawn and swap one half; see figure.yaml. The numbers at
   random are x -> 48271 x mod (2^31 - 1), as in figs/P6/_p6_07.py, so the heap number 1 is the one of the printed picture. */
chbFigure("shuffle-in-frames", (function () {
  var W = 440, H = 270, N = 200, WAY = "#1D4ED8", MANY = "#B45309", GREY = "#6B7280", kept = {}, count = {};
  function heap(seed, steps) {
    var name = seed + ":" + steps, cards = [], x = 7919 * seed, i, j, a, b, k, s;
    if (kept.name === name) return kept.cards;
    function draw(m) { x = x * 48271 % 2147483647; return Math.floor(m * x / 2147483647); }
    for (i = 0; i < N; i++) cards.push(i < N / 2 ? [0, 0] : [1, 1]);
    for (k = 0; k < 10; k++) draw(2);
    for (s = 0; s < steps; s++) {
      i = draw(N);
      j = (i + 1 + draw(N - 1)) % N;
      a = draw(2);
      b = draw(2);
      k = cards[i][a];
      cards[i][a] = cards[j][b];
      cards[j][b] = k;
    }
    kept = { name: name, cards: cards };
    return cards;
  }
  function counts(cards) {
    var n = [0, 0, 0];
    cards.forEach(function (c) { n[c[0] + c[1]] += 1; });
    return n;
  }
  function past(seed) {                                // the number of HD after each ten steps, for the line under the heap
    var s, out = [];
    if (!count[seed]) {
      for (s = 0; s <= 1000; s += 10) out.push(counts(heap(seed, s))[1]);
      count[seed] = out;
    }
    return count[seed];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = counts(heap(v.seed, v.steps));
      return { hd: n[1], hh: n[0], dd: n[2], K: n[1] * n[1] / (n[0] * n[2]), say: n[1] === 0 ? "start" : n[1] < 85 ? "rising" : "steady" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], cards = heap(v.seed, v.steps), line = past(v.seed), i, k, x, y, d = "";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < N; i++) {
        x = 20 + 20 * (i % 20);
        y = 14 + 13.5 * Math.floor(i / 20);
        for (k = 0; k < 2; k++) {
          out.push('<rect x="' + (x + 8.5 * k) + '" y="' + y + '" width="8.5" height="10" fill="' + (cards[i][k] ? MANY : WAY) + '" fill-opacity="' + (cards[i][k] ? 1 : 0.12) + '" stroke="' + (cards[i][k] ? MANY : WAY) + '" stroke-width="0.7"/>');
        }
      }
      function at(s, n) { return [60 + 0.34 * s, 246 - 0.62 * n]; }
      out.push('<line class="axis" x1="60" y1="246" x2="406" y2="246"/><line class="axis" x1="60" y1="246" x2="60" y2="168"/>');
      out.push('<line x1="60" y1="' + at(0, 100)[1] + '" x2="400" y2="' + at(0, 100)[1] + '" stroke="' + GREY + '" stroke-width="0.8" stroke-dasharray="4 3"/>');
      for (i = 0; 10 * i <= v.steps; i++) d += (i ? "L" : "M") + t.f2(at(10 * i, line[i])[0]) + " " + t.f2(at(10 * i, line[i])[1]);
      out.push('<path d="' + d + '" fill="none" stroke="' + MANY + '" stroke-width="1.6"/>');
      k = at(v.steps, m.hd);
      out.push('<circle cx="' + t.f2(k[0]) + '" cy="' + t.f2(k[1]) + '" r="3.6" fill="' + MANY + '"/>');
      out.push('<text class="num" x="54" y="188" text-anchor="end">100</text><text class="num" x="54" y="250" text-anchor="end">0</text>');
      out.push('<text class="num" x="54" y="216" text-anchor="end">HD</text>');
      out.push('<text class="num" x="60" y="262" text-anchor="middle">0</text><text class="num" x="400" y="262" text-anchor="middle">1000</text>');
      out.push('<text class="num" x="230" y="262" text-anchor="middle">' + (vi ? "số bước" : "steps") + "</text>");
      return out.join("");
    }
  };
})());
