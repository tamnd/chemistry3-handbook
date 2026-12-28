/* P9, chapter 7: the share that jumps against the distance, with a taker that you move; see figure.yaml. */
chbFigure("sixth-power-curve", (function () {
  var W = 460, H = 320, X0 = 40, X1 = 440, FOOT = 180, TOP = 34, LINE = 272, GIVER = "#1D4ED8", TAKER = "#A16207";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function X(r) { return X0 + (X1 - X0) * r / 14; }
  function Y(s) { return FOOT - (FOOT - TOP) * s; }
  function share(r, r0) { return 1 / (1 + Math.pow(r / r0, 6)); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(v.r, v.r0);
      return { share: 100 * s, life: 4 * (1 - s), say: s > 0.9 ? "near" : s < 0.1 ? "far" : "reads" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', line = "", k, s = m.share / 100;
      [0, 0.5, 1].forEach(function (g) { out += '<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(g)) + '" y2="' + t.f2(Y(g)) + '"/>' + text("num", X0 - 6, Y(g) + 4, t.num(g, g === 0.5 ? 1 : 0), "end"); });
      for (k = 0; k <= 140; k++) line += (k ? "L" : "M") + t.f2(X(k / 10)) + " " + t.f2(Y(share(k / 10, v.r0)));
      out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + FOOT + '" y2="' + FOOT + '"/>';
      [0, 2, 4, 6, 8, 10, 12, 14].forEach(function (g) { out += '<line class="axis" x1="' + t.f2(X(g)) + '" x2="' + t.f2(X(g)) + '" y1="' + FOOT + '" y2="' + (FOOT + 4) + '"/>' + text("num", X(g), FOOT + 18, g); });
      out += '<line x1="' + t.f2(X(v.r0)) + '" x2="' + t.f2(X(v.r0)) + '" y1="' + t.f2(Y(0.5)) + '" y2="' + FOOT + '" style="stroke:' + ink("#6B7280") + ';stroke-width:1.2;stroke-dasharray:4 3"/>' + text("lab", X(v.r0) + 6, FOOT - 8, "R₀", "start", "#6B7280");
      out += '<path d="' + line + '" style="fill:none;stroke:' + ink(GIVER) + ';stroke-width:2.4"/>';
      [[Y(s), FOOT], [FOOT + 48, LINE - 12]].forEach(function (q) { out += '<line x1="' + t.f2(X(v.r)) + '" x2="' + t.f2(X(v.r)) + '" y1="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '" style="stroke:' + ink(TAKER) + ';stroke-width:1.2;stroke-dasharray:2 3"/>'; });
      out += '<circle cx="' + t.f2(X(v.r)) + '" cy="' + t.f2(Y(s)) + '" r="5.5" style="fill:var(--paper, #fff);stroke:' + ink(TAKER) + ';stroke-width:2.2"/>';
      out += '<line x1="' + X(0) + '" x2="' + t.f2(X(v.r)) + '" y1="' + LINE + '" y2="' + LINE + '" style="stroke:' + ink("#6B7280") + ';stroke-width:1.2"/>';
      out += '<circle cx="' + X(0) + '" cy="' + LINE + '" r="11" style="fill:' + ink(GIVER) + ";fill-opacity:" + (0.25 + 0.75 * (1 - s)).toFixed(2) + ";stroke:" + ink(GIVER) + ';stroke-width:1.6"/>';
      out += '<circle cx="' + t.f2(X(v.r)) + '" cy="' + LINE + '" r="11" style="fill:' + ink(TAKER) + ";fill-opacity:" + (0.1 + 0.9 * s).toFixed(2) + ";stroke:" + ink(TAKER) + ';stroke-width:1.6"/>';
      out += text("lab", 12, LINE + 34, vi ? "chất cho" : "giver", "start", GIVER) + text("lab", Math.min(Math.max(X(v.r), 130), X1 - 66), LINE + 34, (vi ? "chất nhận, " : "taker, ") + t.num(v.r, 2) + " nm", "middle", TAKER);
      return out + text("lab", 12, 18, vi ? "phần nhảy sang (mô hình)" : "share that jumps (model)", "start") + text("lab", X1, FOOT + 40, vi ? "khoảng cách, nm" : "distance, nm", "end");
    }
  };
})());
