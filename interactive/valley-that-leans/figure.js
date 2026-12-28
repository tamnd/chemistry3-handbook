/* M3, chapter 10: a bond as a Morse valley. The slider moves the energy; the two ends of the swing and their middle follow (eq:xpn-middle).
   The still twin is m3-10-valley-that-leans in figs/M3/m3-10-grow.py. */
chbFigure("valley-that-leans", (function () {
  var W = 440, H = 290, WALL = "#4B5563", SWING = "#C2410C", MID = "#BE123C", GREY = "#6B7280";
  function mix(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function ends(e) { var r = Math.sqrt(e); return [-Math.log(1 + r), -Math.log(1 - r)]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = ends(v.e / 100);
      return { inn: -100 * e[0], out: 100 * e[1], mid: 50 * (e[0] + e[1]), say: v.e <= 15 ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = [], q = [], x, k, y, a = ends(v.e / 100), mid = (a[0] + a[1]) / 2;
      function px(x) { return 40 + 380 * (x + 0.7) / 3; }
      function py(e) { return 235 - 255 * e; }
      function word(x, y, s, a) { return '<text class="lab" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
      function line(a, b, c, d, hex, w, dash) { return '<line x1="' + f1(a) + '" y1="' + f1(b) + '" x2="' + f1(c) + '" y2="' + f1(d) + '" style="stroke-width:' + w + ";" + (dash ? "stroke-dasharray:5 4;" : "") + mix("stroke", hex) + '"/>'; }
      for (x = -0.63; x <= 2.25; x += 0.03) p.push(f1(px(x)) + "," + f1(py(Math.pow(1 - Math.exp(-x), 2))));
      for (k = 0; k <= 30; k++) { y = v.e / 100 * k / 30; q.push(f1(px(-0.5 * Math.log(1 - y))) + "," + f1(py(y))); }
      out += line(30, 245, 425, 245, GREY, 1.2) + line(30, 245, 30, 30, GREY, 1.2);
      out += line(px(0), py(0), px(0), 45, GREY, 1.1, true) + '<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:2.6;' + mix("stroke", WALL) + '"/>';
      out += line(px(a[0]), py(v.e / 100), px(a[1]), py(v.e / 100), SWING, 2.2);
      for (k = 0; k < 2; k++) out += '<circle cx="' + f1(px(a[k])) + '" cy="' + f1(py(v.e / 100)) + '" r="5" style="' + mix("fill", SWING) + '"/>';
      out += '<polyline points="' + q.join(" ") + '" style="fill:none;stroke-width:2;' + mix("stroke", MID) + '"/><circle cx="' + f1(px(mid)) + '" cy="' + f1(py(v.e / 100)) + '" r="5.5" style="' + mix("fill", MID) + '"/>';
      out += word(px(0) + 5, 40, vi ? "đáy của thung lũng" : "bottom of the valley", "start") + word(30, 20, vi ? "năng lượng" : "energy", "start");
      return out + word(W / 2, 266, vi ? "khoảng cách giữa hai nguyên tử" : "distance between the two atoms") + word(W / 2, H - 6, vi ? "chấm giữa là điểm giữa của dao động" : "the dot between the ends is the middle of the swing");
    }
  };
})());
