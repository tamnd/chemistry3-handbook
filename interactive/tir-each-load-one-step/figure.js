/* M3, chapter 13: one crack in a wide sheet and a counter of loads. See figure.yaml. */
chbFigure("tir-each-load-one-step", (function () {
  var W = 480, H = 300, A0 = 2.54, END = 288, B = 288 / (1 / 2.54 - 1 / 40.64), RED = "#B91C1C", PULL = "#1D4ED8", CX = 150, CY = 142, S = 2.9;
  function half(n) { return 1 / (1 / A0 - n / B); }
  function f(x) { return String(Math.round(x * 100) / 100); }
  function word(x, y, s, side, colour) { return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (side || "middle") + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
  function arrow(x, y0, y1) {
    var s = y1 < y0 ? 1 : -1;
    return '<path d="M' + x + " " + y0 + "L" + x + " " + (y1 + 5 * s) + '" style="fill:none;stroke:' + PULL + ';stroke-width:2.5"/><path d="M' + x + " " + y1 + "L" + (x - 5) + " " + (y1 + 9 * s) + "L" + (x + 5) + " " + (y1 + 9 * s) + 'Z" style="fill:' + PULL + ';stroke:none"/>';
  }
  function px(n) { return 336 + 124 * n / 300; }
  function py(a) { return 222 - 150 * a / 45; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = half(v.loads);
      return { half: a, step: 1000 * a * a / B, used: 100 * v.loads / END, say: v.loads < 1 ? "start" : v.loads < 154 ? "slow" : v.loads < 270 ? "faster" : "last" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], w = m.half * S, h = 3 + 0.16 * w, d = [], k, n;
      out.push('<rect x="22" y="62" width="256" height="160" style="fill:#9CA3AF;fill-opacity:0.35;stroke:#4B5563;stroke-width:1.5"/>');
      [66, 150, 234].forEach(function (x) { out.push(arrow(x, 56, 30), arrow(x, 228, 254)); });
      out.push('<path d="M' + f(CX - w) + " " + CY + "L" + CX + " " + f(CY - h) + "L" + f(CX + w) + " " + CY + "L" + CX + " " + f(CY + h) + 'Z" class="bg" style="stroke:' + RED + ';stroke-width:2"/>');
      out.push('<path d="M' + CX + " 190v10M" + CX + " 195H" + f(CX + w) + "M" + f(CX + w) + ' 190v10" class="axis" style="fill:none"/>', word(CX - 8, 199, t.num(m.half, 1) + " mm", "end"));
      out.push(word(CX, 18, vi ? "một tấm rộng có vết nứt" : "a wide sheet with a crack"), word(CX, 282, vi ? v.loads + " nghìn lần tải" : v.loads + " thousand loads", "middle", RED));
      out.push('<path d="M336 60V222H470" class="axis" style="fill:none"/>');
      for (k = 0; k <= 96; k += 1) { n = 3 * k; d.push((k ? "L" : "M") + f(px(n)) + " " + f(py(half(n)))); }
      out.push('<path d="' + d.join("") + '" style="fill:none;stroke:' + PULL + ';stroke-width:2.5"/>', '<circle cx="' + f(px(v.loads)) + '" cy="' + f(py(m.half)) + '" r="6" style="fill:' + RED + ';stroke:none"/>');
      [0, 20, 40].forEach(function (a) { out.push(word(330, py(a) + 4, String(a), "end")); });
      [0, 150, 300].forEach(function (u) { out.push(word(px(u), 239, String(u))); });
      out.push(word(398, 42, vi ? "nửa chiều dài, mm" : "half length, mm"), word(398, 264, vi ? "nghìn lần tải" : "thousand loads"));
      return out.join("");
    },
  };
})());
