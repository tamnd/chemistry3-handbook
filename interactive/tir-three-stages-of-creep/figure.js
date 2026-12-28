/* M3, chapter 13: the three stages of creep of an invented bar at one temperature. See figure.yaml. */
chbFigure("tir-three-stages-of-creep", (function () {
  var W = 480, H = 310, X0 = 44, X1 = 440, Y0 = 40, Y1 = 240, END = 2200, RED = "#B91C1C", OLD = "#6B7280";
  function life(k) { return Math.pow(10, 18400 / k - 20); }
  function strain(u) { return 0.3 + 0.8 * (1 - Math.exp(-u / 0.05)) + 1.6 * u + 1.8 * Math.pow(u, 10); }
  function px(h) { return X0 + (X1 - X0) * h / END; }
  function py(s) { return Y1 - (Y1 - Y0) * s / 5; }
  function f(x) { return String(Math.round(x * 100) / 100); }
  function word(x, y, s, side, colour) { return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (side || "middle") + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
  function curve(k, colour, wide, dash) {
    var l = life(k), e = Math.min(l, END), d = [], i, h;
    for (i = 0; i <= 240; i += 1) { h = e * i / 240; d.push((i ? "L" : "M") + f(px(h)) + " " + f(py(strain(h / l)))); }
    return '<path d="' + d.join("") + '" style="fill:none;stroke:' + colour + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = life(v.kelvin);
      return { life: l, days: l / 24, say: l > END ? "still" : l > 500 ? "all" : "short" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x, y, whole = m.life > END;
      [0, 500, 1000, 1500, 2000].forEach(function (h) { out.push('<line class="grid" x1="' + f(px(h)) + '" y1="' + Y0 + '" x2="' + f(px(h)) + '" y2="' + Y1 + '"/>', word(px(h), Y1 + 18, String(h))); });
      [0, 1, 2, 3, 4, 5].forEach(function (s) { out.push('<line class="grid" x1="' + X0 + '" y1="' + f(py(s)) + '" x2="' + X1 + '" y2="' + f(py(s)) + '"/>', word(X0 - 7, py(s) + 4, String(s), "end")); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y1 + '" x2="' + X1 + '" y2="' + Y1 + '"/>', '<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      out.push(word(8, 22, vi ? "độ biến dạng, %" : "strain, %", "start"), word((X0 + X1) / 2, Y1 + 46, vi ? "thời gian, giờ" : "time, hours"), word(472, 22, v.kelvin + " K", "end", RED));
      if (v.kelvin !== 800) out.push(curve(800, OLD, 1.4, true));
      out.push(curve(v.kelvin, RED, 2.8));
      if (whole) out.push('<circle cx="' + X1 + '" cy="' + f(py(strain(END / m.life))) + '" r="5" style="fill:#fff;stroke:' + RED + ';stroke-width:2"/>');
      else {
        x = px(m.life); y = py(strain(1));
        out.push('<path d="M' + f(x - 6) + " " + f(y - 6) + "l12 12M" + f(x + 6) + " " + f(y - 6) + 'l-12 12" style="fill:none;stroke:' + RED + ';stroke-width:2.5"/>');
      }
      return out.join("");
    },
  };
})());
