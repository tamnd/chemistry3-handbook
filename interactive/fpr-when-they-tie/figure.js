/* T3, chapter 11: a lasting cup against paper cups of 30 g each, kg CO2e against uses. See figure.yaml. */
chbFigure("fpr-when-they-tie", (function () {
  var W = 460, H = 290, L = 44, R = 440, TOP = 52, FOOT = 232, ONCE = 30, N = 100, HIGH = 4.5, MASS = "#465B73", PAPER = "#8F5B00";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function tie(v) { return v.wash < ONCE ? 1000 * v.make / (ONCE - v.wash) : null; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = tie(v);
      return { pay: ONCE - v.wash, last: v.make + N * v.wash / 1000, paper: N * ONCE / 1000, say: n === null ? "never" : n > N + 1e-9 ? "late" : "soon" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = tie(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, s;
      function px(u) { return t.f2(L + (R - L) * u / N); }
      function py(k) { return t.f2(FOOT - (FOOT - TOP) * k / HIGH); }
      for (i = 0; i <= 4; i++) {
        out += '<line class="grid" x1="' + L + '" y1="' + py(i) + '" x2="' + R + '" y2="' + py(i) + '"/><text class="num" x="' + (L - 6) + '" y="' + (Number(py(i)) + 4) + '" text-anchor="end">' + i + "</text>";
      }
      for (i = 0; i <= N; i += 20) { out += '<text class="num" x="' + px(i) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + i + "</text>"; }
      out += '<line class="axis" x1="' + L + '" y1="' + FOOT + '" x2="' + R + '" y2="' + FOOT + '"/>';
      out += '<path d="M' + px(0) + " " + py(0) + "L" + px(N) + " " + py(m.paper) + '" style="fill:none;stroke:' + ink(PAPER) + ';stroke-width:2.4;stroke-dasharray:6 4"/>';
      out += '<path d="M' + px(0) + " " + py(v.make) + "L" + px(N) + " " + py(m.last) + '" style="fill:none;stroke:' + ink(MASS) + ';stroke-width:2.4"/>';
      if (n !== null && n <= N + 1e-9) { out += '<circle class="dot-a" cx="' + px(n) + '" cy="' + py(n * ONCE / 1000) + '" r="4.5"/>'; }
      s = n === null ? (vi ? "không có điểm hoà vốn" : "no tie") : (vi ? "hoà vốn sau " : "tie after ") + Math.round(n) + (vi ? " lần" : " uses");
      out += text(8, 18, vi ? "kg CO₂e từ lúc đầu" : "kg CO₂e since the start", "start") + text(W - 8, 18, s, "end");
      out += text(8, 38, vi ? "nét đứt: cốc giấy" : "broken line: paper cups", "start", PAPER) + text(W - 8, 38, vi ? "nét liền: cốc dùng lâu" : "full line: the lasting cup", "end", MASS);
      return out + text(Math.round((L + R) / 2), FOOT + 38, vi ? "số lần dùng" : "uses", "middle");
    }
  };
})());
