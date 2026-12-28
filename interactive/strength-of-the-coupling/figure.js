/* P5, chapter 6: two equal balls on three springs; the first one is pulled out and let go. See figure.yaml. */
chbFigure("strength-of-the-coupling", (function () {
  var W = 460, H = 300, SHAKE = "#C2410C", TURN = "#0F766E", GREY = "#64748B", LAST = 12;
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function ball(x, y, r, name, fill) { return '<circle cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" r="' + r + '" style="fill:' + fill + ';stroke:#1F2328;stroke-width:1.4"/>' + (name ? '<text x="' + x.toFixed(1) + '" y="' + (y + 4.5).toFixed(1) + '" text-anchor="middle" style="font:13px serif;fill:#1F2328">' + name + "</text>" : ""); }
  function balls(x, t) {
    var a = Math.cos(2 * Math.PI * t), b = Math.cos(2 * Math.PI * Math.sqrt(1 + 2 * x) * t);
    return [(a + b) / 2, (a - b) / 2];
  }
  function spring(x1, x2, y, f2) {
    var d = "M" + f2(x1) + " " + y + "H" + f2(x1 + 6), i, n = 16, s = (x2 - x1 - 12) / n;
    for (i = 0; i < n; i++) d += "L" + f2(x1 + 6 + s * (i + 0.5)) + " " + (y + (i % 2 ? 7 : -7));
    return d + "L" + f2(x2 - 6) + " " + y + "H" + f2(x2);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = balls(v.x, v.t);
      return { fast: Math.sqrt(1 + 2 * v.x), one: 100 * p[0], two: 100 * p[1], say: v.x < 0.01 ? "none" : v.x < 0.21 ? "weak" : "strong" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = [160 + 0.4 * m.one, 300 + 0.4 * m.two], y = 44;
      out += '<path class="axis" d="M22 20V68M438 20V68" style="fill:none;stroke-width:3"/>';
      [160, 300].forEach(function (x) { out += '<path class="axis" d="M' + x + ' 22V66" style="fill:none;stroke-dasharray:3 3;stroke-opacity:0.6"/>'; });
      out += '<path d="' + spring(22, p[0], y, t.f2) + spring(p[1], 438, y, t.f2) + '" style="fill:none;stroke:' + ink(GREY) + ';stroke-width:2.2"/>';
      if (v.x >= 0.01) out += '<path d="' + spring(p[0], p[1], y, t.f2) + '" style="fill:none;stroke:' + ink(GREY) + ";stroke-width:" + t.f2(0.7 + 1.5 * v.x) + '"/>';
      out += ball(p[0], y, 14, "1", "#F6C7AC") + ball(p[1], y, 14, "2", "#A9D8D2");
      out += text("num", 230, 88, vi ? "vạch đứt: chỗ nằm yên" : "dashed: places of rest");
      function X(s) { return 60 + 380 * s / LAST; }
      [[0, 138, SHAKE, vi ? "cầu 1" : "ball 1"], [1, 218, TURN, vi ? "cầu 2" : "ball 2"]].forEach(function (w) {
        var d = "", i;
        for (i = 0; i <= 720; i++) d += (i ? "L" : "M") + t.f2(X(LAST * i / 720)) + " " + t.f2(w[1] - 32 * balls(v.x, LAST * i / 720)[w[0]]);
        out += '<path class="axis" d="M60 ' + w[1] + 'H440" style="fill:none;stroke-opacity:0.4"/><path d="' + d + '" style="fill:none;stroke:' + ink(w[2]) + ';stroke-width:1.5"/>' + text("lab", 52, w[1] + 5, w[3], "end");
      });
      out += '<path d="M' + t.f2(X(v.t)) + ' 102V256" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"/>';
      [m.one, m.two].forEach(function (s, i) { out += '<circle cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(138 + 80 * i - 0.32 * s) + '" r="4.5" style="fill:' + ink(i ? TURN : SHAKE) + '"/>'; });
      out += '<path class="axis" d="M60 256H440" style="fill:none"/>';
      [0, 3, 6, 9, 12].forEach(function (s) { out += '<line class="axis" x1="' + t.f2(X(s)) + '" x2="' + t.f2(X(s)) + '" y1="256" y2="260"/>' + text("num", X(s), 273, s); });
      return out + text("lab", 250, 292, vi ? "số lượt đung đưa của một quả cầu" : "swings of one ball by itself");
    }
  };
})());
