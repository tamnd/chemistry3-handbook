/* T6, chapter 9: a block of 7 x 3 x 3 knots joined by 138 pores, a share of them closed by a fixed row of random numbers, to turn. Orange is the shortest way
   from the left face to the right one. What goes through is the solution of the balance in each knot. See figure.yaml. */
chbFigure("pel-pore-in-space", (function () {
  var S = chbSpace, W = 440, H = 290, N = [7, 3, 3], KNOTS = [], LINKS = [], ORDER = [];

  function name(p) { return 9 * p[0] + 3 * p[1] + p[2]; }
  for (var i = 0; i < 63; i++) KNOTS.push([Math.floor(i / 9), Math.floor(i / 3) % 3, i % 3]);
  [0, 1, 2].forEach(function (a) {
    KNOTS.forEach(function (p) {
      if (p[a] === N[a] - 1) return;
      var q = p.slice();
      q[a] += 1;
      LINKS.push([name(p), name(q)]);
    });
  });
  (function () {
    var s = 86;
    LINKS.forEach(function (e, n) { s = s * 48271 % 2147483647; ORDER.push([s, n]); });
    ORDER.sort(function (a, b) { return a[0] - b[0]; });
  })();

  function net(percent) {
    var shut = {}, near = KNOTS.map(function () { return []; }), open = [];
    ORDER.slice(0, Math.floor(138 * percent / 100 + 0.5)).forEach(function (o) { shut[o[1]] = true; });
    LINKS.forEach(function (e, n) {
      if (shut[n]) return;
      open.push(e);
      near[e[0]].push(e[1]);
      near[e[1]].push(e[0]);
    });
    return { near: near, open: open };
  }
  function road(near) {
    var front = [], back = {}, more, last = -1, out = [], k;
    for (k = 0; k < 9; k++) { front.push(k); back[k] = -1; }
    while (front.length && last < 0) {
      more = [];
      front.forEach(function (a) {
        near[a].forEach(function (b) {
          if (b in back) return;
          back[b] = a;
          more.push(b);
          if (b >= 54 && last < 0) last = b;
        });
      });
      front = more;
    }
    while (last >= 0) { out.push(last); last = back[last]; }
    return out.reverse();
  }
  function passes(near) {                                                     /* what comes to a knot is what leaves it */
    var seen = [0, 1, 2, 3, 4, 5, 6, 7, 8], row = {}, m, n, i, j, k, f, c = [], sum = 0;
    for (i = 0; i < seen.length; i++) near[seen[i]].forEach(function (q) { if (seen.indexOf(q) < 0) seen.push(q); });
    seen.forEach(function (p, i) { row[p] = i; });
    n = seen.length;
    m = seen.map(function (p, i) {
      var line = [], k;
      for (k = 0; k <= n; k++) line.push(0);
      line[i] = near[p].length + (p < 9 ? 2 : 0) + (p >= 54 ? 2 : 0);
      near[p].forEach(function (q) { line[row[q]] -= 1; });
      line[n] = p < 9 ? 2 : 0;
      return line;
    });
    for (i = 0; i < n; i++) for (j = i + 1; j < n; j++) {
      f = m[j][i] / m[i][i];
      if (f) for (k = i; k <= n; k++) m[j][k] -= f * m[i][k];
    }
    for (i = n - 1; i >= 0; i--) {
      f = m[i][n];
      for (j = i + 1; j < n; j++) f -= m[i][j] * c[j];
      c[i] = f / m[i][i];
      if (seen[i] >= 54) sum += 2 * c[i];
    }
    return sum * 7 / 9;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var near = net(v.closed).near, r = road(near), steps = Math.max(0, r.length - 1);
      return { steps: steps, through: steps ? 100 * passes(near) : 0, say: !steps ? "blocked" : steps > 6 ? "bends" : v.closed ? "straight" : "open" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 6, scale: 46 }, all = [], vi = t.lang === "vi", now = net(v.closed), r = road(now.near), hot = {};
      var at = KNOTS.map(function (p) { return S.place([p[0] - 3, p[1] - 1, p[2] - 1], o, true); });
      r.forEach(function (a, i) { hot[a] = true; if (i) { hot[a + "," + r[i - 1]] = true; hot[r[i - 1] + "," + a] = true; } });
      now.open.forEach(function (e) {
        var a = at[e[0]], b = at[e[1]], on = hot[e[0] + "," + e[1]];
        all.push({ z: (a.z + b.z) / 2, svg: '<line style="stroke:' + (on ? "#C2570C" : "#A8876A") + '" stroke-width="' + t.f2((on ? 7 : 4) * (a.f + b.f) / 2) + '" stroke-linecap="round" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '"/>' });
      });
      at.forEach(function (a, i) {
        all.push({ z: a.z + 0.01, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2((hot[i] ? 5 : 3.4) * a.f) + '" fill="' + (hot[i] ? "#C2570C" : "#A8876A") + '"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all) +
        '<text class="lab" x="10" y="20" text-anchor="start">' + (vi ? "vào ở mặt đầu, ra ở mặt cuối" : "in at one end face, out at the other") + "</text>";
    },
  };
})());
