/* T4, chapter 14: the cases of a hundred equal towns in one year, by chance alone. The numbers are the ones of towns() in figs/T4/_t4_14.py. */
chbFigure("rtk-hundred-towns", (function () {
  var W = 440, H = 262, SIDE = 21, LEFT = 14, TOP = 34, BASE = 214, WIDE = 164, X0 = 262;

  function towns(mean, draw) {
    var s = 7919 * draw + 104729, out = [], i, u, k, p, total;
    for (i = 0; i < 100; i++) {
      s = s * 16807 % 2147483647;
      u = s / 2147483647; k = 0; p = Math.exp(-mean); total = p;
      while (u > total && k < 60) { k++; p *= mean / k; total += p; }
      out.push(k);
    }
    return out;
  }
  function rule(mean, many) {
    var p = Math.exp(-mean), less = 0, k;
    for (k = 0; k < many; k++) { less += p; p *= mean / (k + 1); }
    return 100 * (1 - less);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = towns(v.mean, v.draw).filter(function (k) { return k >= v.many; }).length;
      return { count: n, rule: rule(v.mean, v.many), say: n === 0 ? "none" : v.many <= v.mean ? "usual" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", all = towns(v.mean, v.draw), out = [], bars = [], i, k, x, y, high = 50, last = 27, bar = WIDE / (last + 1);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      all.forEach(function (n, j) {
        var bad = n >= v.many;
        x = LEFT + SIDE * (j % 10); y = TOP + SIDE * Math.floor(j / 10);
        out.push('<rect class="' + (bad ? "fill-a" : "fill-soft") + '" x="' + (x + 1) + '" y="' + (y + 1) + '" width="' + (SIDE - 2) + '" height="' + (SIDE - 2) + '"/>');
        out.push('<text class="lab" x="' + (x + SIDE / 2) + '" y="' + (y + SIDE / 2 + 4) + '" text-anchor="middle">' + n + "</text>");
      });
      for (i = 0; i <= 50; i += 10) {
        y = BASE - (BASE - TOP) * i / high;
        out.push('<line class="grid" x1="' + X0 + '" y1="' + y + '" x2="' + (X0 + WIDE) + '" y2="' + y + '"/><text class="num" x="' + (X0 - 5) + '" y="' + (y + 3.5) + '" text-anchor="end">' + i + "</text>");
      }
      for (k = 0; k <= last; k++) {
        bars[k] = all.filter(function (n) { return n === k; }).length;
        x = X0 + bar * k;
        if (bars[k]) out.push('<rect class="' + (k >= v.many ? "fill-a" : "fill-grid") + '" x="' + t.f2(x + 0.6) + '" y="' + t.f2(BASE - (BASE - TOP) * bars[k] / high) + '" width="' + t.f2(bar - 1.2) + '" height="' + t.f2((BASE - TOP) * bars[k] / high) + '"/>');
        if (k % 5 === 0) out.push('<text class="num" x="' + t.f2(x + bar / 2) + '" y="' + (BASE + 14) + '" text-anchor="middle">' + k + "</text>");
      }
      x = X0 + bar * v.many;
      out.push('<line class="ref" x1="' + t.f2(x) + '" y1="' + (TOP - 2) + '" x2="' + t.f2(x) + '" y2="' + BASE + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + BASE + '" x2="' + (X0 + WIDE) + '" y2="' + BASE + '"/>');
      out.push('<text class="lab" x="' + LEFT + '" y="18">' + (vi ? "mỗi ô là số ca của một thị trấn" : "one square: the cases of one town") + "</text>");
      out.push('<text class="lab" x="' + X0 + '" y="18">' + (vi ? "số thị trấn" : "number of towns") + "</text>");
      out.push('<text class="lab" x="' + (X0 + WIDE / 2) + '" y="' + (BASE + 34) + '" text-anchor="middle">' + (vi ? "số ca trong một năm" : "cases in one year") + "</text>");
      return out.join("");
    },
  };
})());
