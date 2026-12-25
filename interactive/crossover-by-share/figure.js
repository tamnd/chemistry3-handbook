/* O3, chapter 1: the three bars of a crossover test when a share of the pairs parts and joins by chance, with 100 pairs. Equal amounts of the dark and the light
   reactant. The still twin is figs/O3/o3-01-twenty-five-fifty-twenty-five.py. */
chbFigure("crossover-by-share", (function () {
  var W = 440, H = 290, DARK = "#1E3A5F", LIGHT = "#F2C879", MIXED = "#8C9A8A";
  function half(x, y, side, dark) {
    var r = 8, x1 = x + side * 0.9;
    return '<path stroke="var(--ink, #1a1a1a)" stroke-width="0.8" fill="' + (dark ? DARK : LIGHT) + '" d="M' + x1 + " " + (y - r) + "A" + r + " " + r + " 0 0 " + (side > 0 ? 1 : 0) + " " + x1 + " " + (y + r) + 'Z"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mixed = v.share / 2, same = 50 - v.share / 4;
      return { mixed: mixed, dark: same, light: same, say: v.share === 0 ? "together" : v.share === 100 ? "chance" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], y0 = 236, high = 3.4;
      var bars = [[vi ? "tối" : "dark", m.dark, DARK, [1, 1]], [vi ? "lẫn" : "mixed", m.mixed, MIXED, [1, 0]], [vi ? "sáng" : "light", m.light, LIGHT, [0, 0]]];
      out.push('<line class="axis" x1="70" y1="' + y0 + '" x2="370" y2="' + y0 + '"/>');
      bars.forEach(function (b, k) {
        var x = 95 + 95 * k, up = high * b[1];
        if (up > 0) out.push('<rect x="' + x + '" y="' + (y0 - up).toFixed(1) + '" width="60" height="' + up.toFixed(1) + '" fill="' + b[2] + '" stroke="var(--ink, #1a1a1a)" stroke-width="1"/>');
        out.push('<text class="lab" text-anchor="middle" x="' + (x + 30) + '" y="' + (y0 - up - 8).toFixed(1) + '">' + t.num(b[1], b[1] % 1 ? (b[1] * 2 % 1 ? 2 : 1) : 0) + " %</text>");
        out.push(half(x + 14, y0 + 20, -1, b[3][0]), half(x + 14, y0 + 20, 1, b[3][1]));
        out.push('<text class="lab" x="' + (x + 28) + '" y="' + (y0 + 25) + '">' + b[0] + "</text>");
      });
      return out.join("");
    },
  };
})());
