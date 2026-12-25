/* B1, chapter 13: the soup after each sieve, in an order that the reader chooses; see figure.yaml. */
chbFigure("choose-the-order", (function () {
  var W = 460, H = 420, BASE = 370, TALL = 210, KEEP = 0.88, LEAK = 0.02;
  /* mg in the soup; 1 for like T and 0 for unlike T in charge, oil, partner, size */
  var SOUP = [["T", 30, 1, 1, 1, 1], ["A", 800, 1, 1, 0, 0], ["B", 1200, 0, 1, 0, 1], ["C", 900, 1, 0, 0, 1], ["D", 80, 1, 1, 0, 1], ["E", 1990, 0, 0, 0, 0]];
  var NAMES = { en: ["1 charge", "2 oil", "3 partner", "4 size"], vi: ["1 điện tích", "2 dầu", "3 bạn ghép", "4 cỡ"] };
  function chosen(v) {
    var use = [v.first];
    if (v.second === v.first) return use;
    use.push(v.second);
    if (v.third === v.first || v.third === v.second) return use;
    use.push(v.third);
    use.push(10 - v.first - v.second - v.third);
    return use;
  }
  function work(v) {
    var use = chosen(v), n = Math.min(v.step, use.length), mg = SOUP.map(function (p) { return p[1]; }), volume = 1000, salt = 0, days = 0;
    use.slice(0, n).forEach(function (s) {
      mg = mg.map(function (m, i) { return m * (SOUP[i][1 + s] ? KEEP : LEAK); });
      if ((s === 1 && salt) || (s === 2 && !salt)) days += 1;
      days += s === 4 ? Math.ceil(volume / 10 - 1e-9) : 1;
      if (s !== 4) volume = s === 3 ? 10 : 50;
      salt = s === 1 ? 1 : 0;
    });
    return { use: use, n: n, mg: mg, days: days, all: mg.reduce(function (a, b) { return a + b; }, 0) };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = work(v), share = 100 * w.mg[0] / w.all, say;
      if (w.use.length < 4) say = "twice";
      else say = w.n === 0 ? "soup" : w.n === 4 ? "done" : share >= 50 ? "half" : "going";
      return { all: w.all, share: share, days: w.days, say: say };
    },
    draw: function (v, m, t) {
      var w = work(v), names = NAMES[t.lang] || NAMES.en, svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      for (var i = 0; i < 4; i++) {
        var x = 14 + 110 * i, on = i < w.n, name = i < w.use.length ? names[w.use[i] - 1] : "?";
        svg += '<rect x="' + x + '" y="18" width="102" height="40" rx="6" fill="' + (on ? "#0F6868" : "#FFFFFF") + '" stroke="#0F6868" stroke-width="1.5"/>';
        svg += '<text class="lab" x="' + (x + 51) + '" y="44" text-anchor="middle" style="font-size:16px;fill:' + (on ? "#FFFFFF" : "#0F6868") + '">' + name + "</text>";
      }
      svg += '<line x1="20" y1="' + BASE + '" x2="' + (W - 20) + '" y2="' + BASE + '" stroke="#6B7280" stroke-width="1.5"/>';
      SOUP.forEach(function (p, k) {
        var share = w.mg[k] / w.all, h = Math.max(1, TALL * share), x = 24 + 70 * k, colour = k === 0 ? "#B45309" : "#6B7280";
        svg += '<rect x="' + x + '" y="' + t.f2(BASE - h) + '" width="48" height="' + t.f2(h) + '" fill="' + colour + '"/>';
        svg += '<text class="lab" x="' + (x + 24) + '" y="' + t.f2(BASE - h - 8) + '" text-anchor="middle" style="font-size:15px">' + t.num(100 * share, 1) + " %</text>";
        svg += '<text class="lab" x="' + (x + 24) + '" y="' + (BASE + 24) + '" text-anchor="middle" style="font-size:18px">' + p[0] + "</text>";
      });
      return svg;
    }
  };
})());
