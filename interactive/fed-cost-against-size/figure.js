/* T4, chapter 2: the cost of a plant against its size (left) and the cost that each tonne must carry (right). */
chbFigure("fed-cost-against-size", (function () {
  var W = 440, H = 226, WIDE = 160, TOP = 34, FOOT = 184;

  function comma(x, vi) { return vi ? x.replace(".", ",") : x; }
  function frame(left, title, ticks, high, vi) {
    var out = [];
    function py(y) { return FOOT - (FOOT - TOP) * y / high; }
    ticks.forEach(function (y) {
      out.push('<line class="grid" x1="' + left + '" y1="' + py(y) + '" x2="' + (left + WIDE) + '" y2="' + py(y) + '"/>');
      out.push('<text class="num" x="' + (left - 6) + '" y="' + (py(y) + 3.5) + '" text-anchor="end">' + y + "</text>");
    });
    [0, 2, 4, 6, 8, 10].forEach(function (x) {
      out.push('<text class="num" x="' + (left + WIDE * x / 10) + '" y="' + (FOOT + 14) + '" text-anchor="middle">' + x + "</text>");
    });
    out.push('<line class="axis" x1="' + left + '" y1="' + TOP + '" x2="' + left + '" y2="' + FOOT + '"/>');
    out.push('<line class="axis" x1="' + left + '" y1="' + FOOT + '" x2="' + (left + WIDE) + '" y2="' + FOOT + '"/>');
    out.push('<text class="lab" x="' + (left - 18) + '" y="18" text-anchor="start">' + title + "</text>");
    out.push('<text class="lab" x="' + (left + WIDE / 2) + '" y="' + (FOOT + 32) + '" text-anchor="middle">' + (vi ? "cỡ nhà máy" : "size of the plant") + "</text>");
    return out.join("");
  }
  function curve(left, high, f, from, t) {
    var d = "", k, x;
    for (k = 0; k <= 90; k++) {
      x = from + (10 - from) * k / 90;
      d += (k ? "L" : "M") + t.f2(left + WIDE * x / 10) + " " + t.f2(FOOT - (FOOT - TOP) * f(x) / high);
    }
    return '<path class="path" d="' + d + '"/>';
  }
  function point(left, high, x, y, word, t) {
    var px = left + WIDE * x / 10, py = FOOT - (FOOT - TOP) * y / high, back = x > 7;
    return '<circle class="dot-a" r="4.5" cx="' + t.f2(px) + '" cy="' + t.f2(py) + '"/><text class="lab" x="' + t.f2(px + (back ? 0 : 9)) + '" y="' + t.f2(py - 9) + '" text-anchor="' + (back ? "end" : "start") + '">' + word + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cost = Math.pow(v.size, v.power);
      return { cost: cost, each: 100 * cost / v.size, say: v.size === 1 ? "one" : v.power > 0.999 ? "same" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = 34, b = 262;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'
        + frame(a, vi ? "chi phí nhà máy" : "cost of the plant", [0, 2, 4, 6, 8, 10], 11, vi)
        + '<line class="ref" x1="' + a + '" y1="' + FOOT + '" x2="' + (a + WIDE) + '" y2="' + t.f2(FOOT - (FOOT - TOP) * 10 / 11) + '"/>'
        + curve(a, 11, function (x) { return Math.pow(x, v.power); }, 0, t)
        + point(a, 11, v.size, m.cost, comma(m.cost.toFixed(2), vi), t)
        + frame(b, vi ? "chi phí mỗi tấn, %" : "cost for each tonne, %", [0, 20, 40, 60, 80, 100], 115, vi)
        + curve(b, 115, function (x) { return 100 * Math.pow(x, v.power - 1); }, 1, t)
        + point(b, 115, v.size, m.each, m.each.toFixed(0), t);
    },
  };
})());
