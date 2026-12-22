/* F4, chapter 6: up to three exchanges of two neighbours of one carbon. The start is L-alanine as in
   figs/F4/f4-06-two-exchanges.py. The hand of each drawing comes from the places of the groups and not from the count. */
chbFigure("exchange-counter", (function () {
  var W = 480, H = 226, PAIRS = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]];
  var NAMES = [["C", "H3"], ["C", "OOH"], ["N", "H2"], ["H", ""]];
  var PLACES = [[150, 0], [30, 0], [242, 1], [298, -1]];                 /* the angle on the page, and the depth */

  function point(k) {
    var a = PLACES[k][0] * Math.PI / 180;
    return [Math.cos(a), Math.sin(a), 0.8 * PLACES[k][1]];
  }
  /* +1 or -1: the way round of the groups 1, 2, 3 as seen from group 0. at[g] is the place of group g. */
  function hand(at) {
    var p = at.map(point), d = [1, 2, 3].map(function (g) { return [0, 1, 2].map(function (i) { return p[g][i] - p[0][i]; }); });
    var x = d[0][0] * (d[1][1] * d[2][2] - d[1][2] * d[2][1]) - d[0][1] * (d[1][0] * d[2][2] - d[1][2] * d[2][0]) + d[0][2] * (d[1][0] * d[2][1] - d[1][1] * d[2][0]);
    return x > 0 ? 1 : -1;
  }
  function run(v) {
    var at = [0, 1, 2, 3], all = [at];
    [v.one, v.two, v.three].forEach(function (n) {
      at = at.slice();
      if (n) { var p = PAIRS[n - 1], q = at[p[0]]; at[p[0]] = at[p[1]]; at[p[1]] = q; }
      all.push(at);
    });
    return all;
  }
  var FIRST = hand([0, 1, 2, 3]);
  function small(s) { return s.replace(/(\d)/g, '<tspan dy="2.5" font-size="8">$1</tspan><tspan dy="-2.5">\u200b</tspan>'); }
  function name(g) { return NAMES[g][0] + NAMES[g][1]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var end = run(v)[3], count = [v.one, v.two, v.three].filter(function (n) { return n > 0; }).length;
      var moved = end.filter(function (k, g) { return k !== g; }).length, l = hand(end) === FIRST;
      return { count: count, moved: moved, say: !count ? "start" : !moved ? "back" : l ? "even" : "odd" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", all = run(v), picks = [v.one, v.two, v.three], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      all.forEach(function (at, step) {
        var cx = 60 + 120 * step, cy = 72, pick = step < 3 && picks[step] ? PAIRS[picks[step] - 1] : [], l = hand(at) === FIRST;
        at.forEach(function (k, g) {
          var a = PLACES[k][0] * Math.PI / 180, u = [Math.cos(a), -Math.sin(a)], x = cx + 36 * u[0], y = cy + 36 * u[1], e = 27, n = [-u[1], u[0]], i, r, w;
          if (pick.indexOf(g) >= 0) out += '<circle class="fill-soft" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="12"/>';
          if (k === 2) out += '<path fill="currentColor" d="M' + cx + " " + cy + "L" + t.f2(cx + e * u[0] + 4 * n[0]) + " " + t.f2(cy + e * u[1] + 4 * n[1]) + "L" + t.f2(cx + e * u[0] - 4 * n[0]) + " " + t.f2(cy + e * u[1] - 4 * n[1]) + 'Z"/>';
          else if (k === 3) for (i = 1; i <= 7; i++) {
            r = e * i / 7; w = 0.6 + 3.6 * i / 7;
            out += '<line stroke="currentColor" stroke-width="1.3" x1="' + t.f2(cx + r * u[0] + w * n[0]) + '" y1="' + t.f2(cy + r * u[1] + w * n[1]) + '" x2="' + t.f2(cx + r * u[0] - w * n[0]) + '" y2="' + t.f2(cy + r * u[1] - w * n[1]) + '"/>';
          } else out += '<line stroke="currentColor" stroke-width="1.6" x1="' + cx + '" y1="' + cy + '" x2="' + t.f2(cx + e * u[0]) + '" y2="' + t.f2(cy + e * u[1]) + '"/>';
          var left = u[0] < -0.35, s = left ? (g === 1 ? "HOOC" : NAMES[g][1] + NAMES[g][0]) : name(g);
          out += '<text style="font-size:11px" fill="currentColor" x="' + t.f2(x + (left ? 4 : -4)) + '" y="' + t.f2(y + 4) + '"' + (left ? ' text-anchor="end"' : "") + ">" + small(s) + "</text>";
        });
        out += '<text class="' + (l ? "num a" : "num") + '" x="' + cx + '" y="136" text-anchor="middle"' + (l ? ' font-weight="bold"' : "") + ">" + (l ? "L-alanine" : "D-alanine") + "</text>";
        if (step < 3) out += '<text class="lab" x="' + (cx + 60) + '" y="24" text-anchor="middle">' + (picks[step] ? (vi ? "đổi " : "exchange ") + picks[step] : (vi ? "không đổi" : "none")) + '</text><path class="line" d="M' + (cx + 48) + " 31h23m-6 -3.5l6 3.5l-6 3.5" + '"/>';
      });
      PAIRS.forEach(function (p, i) {
        var on = picks.indexOf(i + 1) >= 0;
        out += '<text class="num" x="' + (62 + 135 * (i % 3)) + '" y="' + (178 + 22 * Math.floor(i / 3)) + '"' + (on ? ' font-weight="bold"' : "") + ">" + (i + 1) + ": " + small(name(p[0])) + (vi ? " và " : " and ") + small(name(p[1])) + "</text>";
      });
      return out + '<line class="grid" x1="20" y1="154" x2="460" y2="154"/>';
    },
  };
})());
