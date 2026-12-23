/* E1, chapter 11: the red, green and blue points of a screen, from near and from far; see figure.yaml. The still picture is
   figs/E1/e1-11-points-that-glow.py. */
chbFigure("three-points", (function () {
  var W = 400, H = 226, C = [["R", 0], ["G", 1], ["B", 2]];
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function hex(a) { return "#" + a.map(function (q) { var s = Math.round((255 * q) / 4).toString(16); return s.length < 2 ? "0" + s : s; }).join(""); }
  function name(r, g, b) {
    var on = (r > 0) + (g > 0) + (b > 0);
    if (!on) return "black";
    if (r === g && g === b) return r === 4 ? "white" : "grey";
    if (on === 1) return "one";
    if (on === 2 && r === g) return "yellow";
    return on === 2 ? "two" : "mixed";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { kinds: (v.r > 0) + (v.g > 0) + (v.b > 0), say: name(v.r, v.g, v.b) }; },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", a = [v.r, v.g, v.b], i, j, k, x, y, one;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="20" y="28" width="170" height="150" fill="#101010"/>');
      for (i = 0; i < 3; i++) for (j = 0; j < 2; j++) for (k = 0; k < 3; k++) {
        x = 27 + 54 * i + 17 * k; y = 35 + 70 * j;
        one = [0, 0, 0]; one[k] = a[k];
        out.push('<rect x="' + x + '" y="' + y + '" width="14" height="64" rx="3" fill="' + (a[k] ? hex(one) : "#1c1c1c") + '" stroke="#5a5a5a" stroke-width="0.8"/>');
        if (!j) out.push('<text x="' + (x + 7) + '" y="' + (y + 13) + '" text-anchor="middle" font-size="10" fill="#fff" stroke="#000" stroke-width="2.4" paint-order="stroke">' + C[k][0] + "</text>");
      }
      out.push('<rect x="226" y="28" width="150" height="150" fill="' + hex(a) + '" stroke="#6B7280" stroke-width="1.2"/>');
      out.push(text("lab", 105, 18, vi ? "nhìn thật gần" : "from near"), text("lab", 301, 18, vi ? "nhìn từ xa" : "from far"));
      out.push(text("num", 105, 196, vi ? "sáu điểm ảnh, mỗi điểm có R, G, B" : "six places, each with R, G and B"));
      out.push(text("num", 105, 213, "R " + 25 * v.r + "%, G " + 25 * v.g + "%, B " + 25 * v.b + "%"));
      out.push(text("num", 301, 196, vi ? "mắt cộng ba màu lại" : "the eye adds the three"));
      return out.join("");
    },
  };
})());
