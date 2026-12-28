/* M3, chapter 8: the order of a magnet that gets warm, as a net of moments and as a point on the curve. See figure.yaml. */
chbFigure("heat-against-order", (function () {
  var W = 480, H = 300, UP = "#1D4ED8", DOWN = "#B45309", LINE = "#B91C1C", X0 = 262, WIDE = 200, Y0 = 236, HIGH = 180;
  function order(t) {
    var a = 1e-12, b = 1, m, k;
    if (t >= 1) return 0;
    if (t <= 0) return 1;
    for (k = 0; k < 80; k += 1) { m = (a + b) / 2; if (Math.tanh(m / t) > m) a = m; else b = m; }
    return (a + b) / 2;
  }
  function px(p) { return X0 + WIDE * p / 120; }
  function py(m) { return Y0 - HIGH * m; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (style || "") + '">' + s + "</text>"; }
  function arrow(x, y, up, long, colour, wide) {
    var s = up ? 1 : -1, tip = y - s * long / 2;
    return '<path d="M' + f(x) + " " + f(y + s * long / 2) + "L" + f(x) + " " + f(tip + s * 5) + '" style="fill:none;stroke:' + colour + ";stroke-width:" + wide + '"/><path d="M' + f(x) + " " + f(tip) + "L" +
      f(x - 4.5) + " " + f(tip + s * 8) + "L" + f(x + 4.5) + " " + f(tip + s * 8) + 'Z" style="fill:' + colour + ';stroke:none"/>';
  }
  function f(x) { return String(Math.round(x * 100) / 100); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = v.share / 100, m = order(t);
      return { order: 100 * m, up: 50 * (1 + m), iron: t * 1043 - 273.15, say: t >= 1 ? "none" : m >= 0.9 ? "nearly" : m >= 0.5 ? "falls" : "last" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = [], turned = 100 - Math.round(m.up);
      for (k = 0; k < 100; k += 1) {
        // The place 37 k + 11 (mod 100) visits each moment once, so the moments turn one after the other and far apart.
        var up = (37 * k + 11) % 100 >= turned;
        out.push(arrow(22 + 20 * (k % 10), 62 + 19.5 * Math.floor(k / 10), up, 15, up ? UP : DOWN, 2));
      }
      out.push(word(112, 34, vi ? "100 mômen từ" : "100 moments"), word(112, 280, Math.round(m.up) + (vi ? " lên, " : " up, ") + turned + (vi ? " xuống" : " down")));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X0 + WIDE) + '" y2="' + Y0 + '"/>', '<line class="axis" x1="' + X0 + '" y1="' + py(1) + '" x2="' + X0 + '" y2="' + Y0 + '"/>');
      [0, 50, 100].forEach(function (s) { out.push(word(X0 - 6, py(s / 100) + 5, String(s), "end")); });
      [0, 50, 100].forEach(function (p) { out.push('<line class="axis" x1="' + f(px(p)) + '" y1="' + Y0 + '" x2="' + f(px(p)) + '" y2="' + (Y0 + 5) + '"/>', word(f(px(p)), Y0 + 20, String(p))); });
      out.push(word(X0 - 28, 34, vi ? "trật tự, %" : "order, %", "start"), word(X0 + WIDE / 2 - 4, Y0 + 44, vi ? "nhiệt độ, % của Curie" : "temperature, % of Curie"));
      for (k = 0; k <= 100; k += 1) d.push((k ? "L" : "M") + f(px(k)) + " " + f(py(order(k / 100))));
      out.push('<path d="' + d.join("") + "L" + f(px(120)) + " " + Y0 + '" style="fill:none;stroke:' + LINE + ';stroke-width:2.5"/>');
      out.push('<circle cx="' + f(px(v.share)) + '" cy="' + f(py(m.order / 100)) + '" r="6" style="fill:' + LINE + ";stroke:" + LINE + '"/>');
      return out.join("");
    },
  };
})());
