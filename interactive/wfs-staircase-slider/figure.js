/* T1, chapter 11: the rounds as a staircase; the reader turns the plant's line; see figure.yaml. */
chbFigure("wfs-staircase-slider", (function () {
  var W = 480, H = 330, X0 = 52, Y0 = 290, SIDE = 260, TOP = 400, BLUE = "#1F5FBF", STEP = "#6D28D9", RED = "#D9480F";
  function px(u) { return X0 + SIDE * u / TOP; }
  function py(u) { return Y0 - SIDE * u / TOP; }
  function hold(u) { return Math.max(0, Math.min(TOP, u)); }
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (extra || "") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = Math.round(v.slope * 100) / 100, b = v.height, x = v.first, g1 = b + q * x, g2 = b + q * g1, s = Math.abs(q);
      return { one: g1, two: g2, end: q === 1 ? null : b / (1 - q), rounds: s > 0 && s < 1 ? Math.ceil(Math.log(0.01) / Math.log(s) - 1e-9) : s === 0 ? 1 : null,
        say: q === 1 ? "level" : q > 1 ? "away" : q > 0 ? "climb" : q === 0 ? "once" : q > -1 ? "spiral" : q === -1 ? "swing" : "wild" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", q = Math.round(v.slope * 100) / 100, b = v.height, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, d, x, y;
      [0, 100, 200, 300, 400].forEach(function (u) {
        out += '<line class="axis" style="stroke-opacity:0.18" x1="' + px(u) + '" x2="' + px(u) + '" y1="' + py(0) + '" y2="' + py(TOP) + '"/><line class="axis" style="stroke-opacity:0.18" x1="' + px(0) + '" x2="' + px(TOP) + '" y1="' + py(u) + '" y2="' + py(u) + '"/>';
        out += text(px(u), Y0 + 16, String(u)) + text(X0 - 7, py(u) + 4, String(u), "end");
      });
      out += '<path class="axis" d="M' + px(0) + " " + py(TOP) + "V" + py(0) + "H" + px(TOP) + '" fill="none"/>';
      out += '<path class="axis" style="stroke-opacity:0.6" stroke-width="1.8" d="M' + px(0) + " " + py(0) + "L" + px(TOP) + " " + py(TOP) + '"/>';
      /* the plant's line, as far as it runs inside the square */
      var lo = 0, hi = TOP;
      if (q > 0) hi = Math.min(TOP, (TOP - b) / q); else if (q < 0) hi = Math.min(TOP, -b / q);
      out += '<path d="M' + px(lo).toFixed(1) + " " + py(b).toFixed(1) + "L" + px(hi).toFixed(1) + " " + py(b + q * hi).toFixed(1) + '" fill="none" stroke="' + BLUE + '" stroke-width="2.4"/>';
      x = v.first; d = "M" + px(x).toFixed(1) + " " + py(0); 
      for (k = 0; k < 40; k++) {
        y = b + q * x;
        d += "V" + py(hold(y)).toFixed(1);
        if (y < 0 || y > TOP) break;
        d += "H" + px(y).toFixed(1);
        if (Math.abs(y - x) < 0.3) break;
        x = y;
      }
      out += '<path d="' + d + '" fill="none" stroke="' + STEP + '" stroke-width="1.6"/><circle cx="' + px(v.first).toFixed(1) + '" cy="' + py(0) + '" r="4.5" fill="' + STEP + '"/>';
      if (m.end !== null && m.end >= 0 && m.end <= TOP) out += '<circle class="bg" cx="' + px(m.end).toFixed(1) + '" cy="' + py(m.end).toFixed(1) + '" r="5.5" style="stroke:' + RED + ';stroke-width:2.2"/>';
      out += text(8, 16, vi ? "quay về, mol" : "comes back, mol", "start") + text(px(200), Y0 + 34, vi ? "lần đoán, mol" : "guess, mol");
      out += text(326, 62, vi ? "đường của nhà máy" : "the plant's line", "start", ";fill:" + BLUE) + text(326, 80, "g(x) = " + t.num(b, 0) + (q < 0 ? " − " : " + ") + t.num(Math.abs(q), 2) + " x", "start", ";fill:" + BLUE);
      out += text(326, 118, vi ? "đường hai số bằng nhau" : "equal numbers", "start") + text(326, 156, vi ? "các vòng, từ" : "the rounds, from", "start", ";fill:" + STEP) + text(326, 174, t.num(v.first, 0) + " mol", "start", ";fill:" + STEP);
      var where = m.end === null ? (vi ? ["hai đường", "không cắt nhau"] : ["the lines", "never cross"]) : m.end < 0 ? (vi ? ["cắt nhau ở chỗ", "nhỏ hơn không"] : ["they cross below", "zero"]) : [(vi ? "cắt nhau tại" : "they cross at"), t.num(m.end, 0) + " mol" + (m.end > TOP ? (vi ? ", ngoài hình" : ", outside") : "")];
      return out + text(326, 212, where[0], "start", ";fill:" + RED) + text(326, 230, where[1], "start", ";fill:" + RED);
    },
  };
})());
