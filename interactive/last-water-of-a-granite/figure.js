/* E4, chapter 12: what the last melt of a granite holds; see figure.yaml. */
chbFigure("last-water-of-a-granite", (function () {
  var W = 460, H = 270, SET = [[0, "#2F6FB3"], [0.5, "#6B7280"], [5, "#C2570C"]];
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function curve(points, hex, wide, dash) {
    return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '" style="fill:none;stroke:' + hex + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function px(s) { return 40 + 2.75 * (100 - s); }
  function py(w) { return 222 - 9.2 * w; }
  function times(s, d) { return Math.pow(s / 100, d - 1); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.share;
      return { none: times(s, 0), little: times(s, 0.5), much: times(s, 5), say: s >= 100 ? "start" : s > 30 ? "early" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, s, p, x = px(v.share), w, y;
      for (i = 0; i <= 20; i += 5) out += line(px(100), py(i), px(5), py(i), "var(--rule, #9aa3af)", 0.5) + text("num", px(100) - 7, py(i) + 4, "" + i, "end");
      for (i = 0; i < 6; i++) { s = [100, 80, 60, 40, 20, 5][i]; out += line(px(s), 222, px(s), 226, "var(--ink, #1a1a1a)", 1) + text("num", px(s), 239, "" + s); }
      out += line(px(100), 30, px(100), 222, "var(--ink, #1a1a1a)", 1.2) + line(px(100), 222, px(5), 222, "var(--ink, #1a1a1a)", 1.2);
      out += text("lab", 8, 18, vi ? "số lần so với lúc đầu" : "times the start", "start") + text("lab", px(52), 259, vi ? "phần trăm còn nóng chảy" : "percent still melt");
      out += line(x, 30, x, 222, "var(--ink, #1a1a1a)", 1, true);
      for (k = 0; k < 3; k++) {
        p = [];
        for (i = 0; i <= 190; i++) { s = 100 - i / 2; p.push([px(s), py(times(s, SET[k][0]))]); }
        out += curve(p, ink(SET[k][1]), 2.4);
        out += '<circle cx="' + x.toFixed(1) + '" cy="' + py(times(v.share, SET[k][0])).toFixed(1) + '" r="5" style="fill:' + ink(SET[k][1]) + '"/>';
      }
      // right: how high each element stands now, with a line at the start
      for (k = 0; k < 3; k++) {
        w = times(v.share, SET[k][0]); y = 330 + 42 * k;
        out += '<rect x="' + y + '" y="' + py(w).toFixed(1) + '" width="28" height="' + (9.2 * w).toFixed(1) + '" style="fill:' + ink(SET[k][1]) + ';fill-opacity:.75"/>';
        out += text("num", y + 14, Math.min(py(w), w < 1 ? py(1) : 270) - 5, w < 0.01 ? (vi ? "gần 0" : "near 0") : w >= 9.95 ? w.toFixed(0) : t.num(w, w < 0.1 ? 2 : 1)) + text("lab", y + 14, 239, vi && k === 1 ? "0,5" : "" + SET[k][0]);
      }
      return out + line(324, py(1), 448, py(1), "var(--ink, #1a1a1a)", 1, true) + line(324, 222, 448, 222, "var(--ink, #1a1a1a)", 1.2) + text("lab", 386, 259, "D");
    }
  };
})());
