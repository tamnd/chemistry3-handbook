/* I3, chapter 13: the shares of the three chains on two paths, against the share of the pentene that has changed. Computed. See figure.yaml. */
chbFigure("first-minutes-decide", (function () {
  var W = 480, H = 300, PAIR = "#BE123C", HALF = "#1D4ED8", BARS = ["#1D4ED8", "#0F766E", "#B45309"];
  var X0 = 52, X1 = 264, Y0 = 236, Y1 = 60;
  function X(p) { return X0 + (X1 - X0) * p / 50; }
  function Y(s) { return Y0 - (Y0 - Y1) * s / 100; }
  function middle(p) {                                          // in percent, on the path pair by pair, when p percent of the pentene have changed
    var u = 1 - p / 50;
    if (u >= 1) return 100;
    return u < 1e-9 ? 50 : 100 * (0.5 - (u - u * u) / (2 * Math.log(u)));
  }
  function word(x, y, s, side, hue) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "start") + '"' + (hue ? ' style="fill:' + hue + '"' : "") + ">" + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "changed" },
    model: function (v) {
      var a = middle(v.changed), gap = a - 50;
      return { pairs: a, halves: 50, gap: gap, say: v.changed === 0 ? "first" : gap >= 15 ? "early" : gap >= 3 ? "late" : "mixed" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = [], k;
      [0, 50, 100].forEach(function (s) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(s)) + '" x2="' + X1 + '" y2="' + t.f2(Y(s)) + '"/>', word(X0 - 8, t.f2(Y(s) + 4), String(s), "end"));
      });
      [0, 25, 50].forEach(function (p) { out.push('<line class="axis" x1="' + X(p) + '" y1="' + Y0 + '" x2="' + X(p) + '" y2="' + (Y0 + 5) + '"/>', word(X(p), Y0 + 20, String(p), "middle")); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 10) + '"/>');
      out.push(word(12, 26, vi ? "mạch giữa, %" : "middle chain in %"), word((X0 + X1) / 2, Y0 + 44, vi ? "phần pentene đã đổi, %" : "changed share of the pentene in %", "middle"));
      for (k = 0; k <= 100; k += 1) d.push(t.f2(X(k / 2)) + "," + t.f2(Y(middle(k / 2))));
      out.push('<polyline points="' + d.join(" ") + '" style="fill:none;stroke:' + PAIR + ';stroke-width:2.4"/>');
      out.push('<line x1="' + X0 + '" y1="' + t.f2(Y(50)) + '" x2="' + X1 + '" y2="' + t.f2(Y(50)) + '" style="stroke:' + HALF + ';stroke-width:2.4"/>');
      out.push('<line x1="' + t.f2(X(v.changed)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.changed)) + '" y2="' + t.f2(Y(m.pairs)) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1;stroke-dasharray:4 3"/>');
      [[m.pairs, PAIR], [50, HALF]].forEach(function (q) { out.push('<circle cx="' + t.f2(X(v.changed)) + '" cy="' + t.f2(Y(q[0])) + '" r="5.5" style="fill:' + q[1] + '"/>'); });
      // the bars of the three chains: one group for each path
      [[vi ? "từng cặp" : "pair by pair", m.pairs, 118, PAIR], [vi ? "từng nửa" : "half by half", 50, 236, HALF]].forEach(function (g) {
        out.push(word(382, g[2] - 82, g[0], "middle", g[3]), '<line class="axis" x1="296" y1="' + g[2] + '" x2="468" y2="' + g[2] + '"/>');
        [(100 - g[1]) / 2, g[1], (100 - g[1]) / 2].forEach(function (s, i) {
          var h = 0.58 * s, x = 324 + 58 * i;
          out.push('<rect x="' + (x - 18) + '" y="' + t.f2(g[2] - h) + '" width="36" height="' + t.f2(h) + '" style="fill:' + BARS[i] + ";fill-opacity:0.5;stroke:" + BARS[i] + ';stroke-width:1.5"/>');
          out.push(word(x, t.f2(g[2] - h - 5), t.num(s, 0), "middle"), word(x, g[2] + 18, String(9 + i), "middle"));
        });
      });
      out.push(word(382, Y0 + 44, vi ? "số nguyên tử carbon" : "carbon atoms", "middle"));
      return out.join("");
    },
  };
})());
