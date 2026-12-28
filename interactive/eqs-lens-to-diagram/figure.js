/* T2, chapter 8: one temperature on the lens of benzene and toluene is one point on the square. Raoult's law with the Antoine constants of the NIST WebBook. */
chbFigure("eqs-lens-to-diagram", (function () {
  var W = 440, H = 260, BAR = 1.01325, SIDE = 160, TOP = 46, LEFT = 44, RIGHT = 262;

  function pressure(a, b, c, t) { return Math.pow(10, a - b / (t + 273.15 + c)); }
  function pair(t) {
    var light = pressure(4.01814, 1203.835, -53.226, t), heavy = pressure(4.07827, 1343.943, -53.773, t), x = (BAR - heavy) / (light - heavy);
    return [x, x * light / BAR];
  }
  function up(t) { return TOP + SIDE * (112 - t) / 34; }
  function curve(which) {
    var d = [], k, t, p;
    for (k = 0; k <= 60; k++) {
      t = 80.1 + 30.5 * k / 60;
      p = pair(t);
      p = p.map(function (q) { return Math.min(1, Math.max(0, q)); });
      d.push(which === 2 ? (RIGHT + SIDE * p[0]).toFixed(1) + " " + (TOP + SIDE * (1 - p[1])).toFixed(1) : (LEFT + SIDE * p[which]).toFixed(1) + " " + up(t).toFixed(1));
    }
    return '<path class="path" fill="none" d="M' + d.join("L") + '"/>';
  }
  function line(kind, a, b, c, d) { return '<line class="' + kind + '" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }
  function text(kind, x, y, s, side) { return '<text class="' + kind + '" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pair(v.t);
      return { x: 100 * p[0], y: 100 * p[1], alpha: p[1] / (1 - p[1]) * (1 - p[0]) / p[0], say: p[0] < 0.12 ? "toluene" : p[0] > 0.88 ? "benzene" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", x = m.x / 100, y = m.y / 100, h = up(v.t), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = 80; k <= 110; k += 10) { out.push(line("grid", LEFT, up(k), LEFT + SIDE, up(k)), text("num", LEFT - 5, up(k) + 4, k, "end")); }
      for (k = 0; k <= 1; k += 0.5) {
        out.push(line("grid", RIGHT + SIDE * k, TOP, RIGHT + SIDE * k, TOP + SIDE), line("grid", RIGHT, TOP + SIDE * k, RIGHT + SIDE, TOP + SIDE * k));
        out.push(text("num", LEFT + SIDE * k, TOP + SIDE + 15, 100 * k), text("num", RIGHT + SIDE * k, TOP + SIDE + 15, 100 * k));
        out.push(text("num", RIGHT - 5, TOP + SIDE * (1 - k) + 4, 100 * k, "end"));
      }
      out.push(line("axis", LEFT, TOP, LEFT, TOP + SIDE), line("axis", LEFT, TOP + SIDE, LEFT + SIDE, TOP + SIDE));
      out.push(line("axis", RIGHT, TOP, RIGHT, TOP + SIDE), line("axis", RIGHT, TOP + SIDE, RIGHT + SIDE, TOP + SIDE), line("axis", RIGHT, TOP + SIDE, RIGHT + SIDE, TOP));
      out.push(curve(0), curve(1), curve(2));
      out.push(line("path", LEFT + SIDE * x, h, LEFT + SIDE * y, h), line("ref", LEFT + SIDE * x, h, LEFT + SIDE * x, TOP + SIDE), line("ref", LEFT + SIDE * y, h, LEFT + SIDE * y, TOP + SIDE));
      out.push(line("ref", RIGHT + SIDE * x, TOP + SIDE * (1 - y), RIGHT + SIDE * x, TOP + SIDE), line("ref", RIGHT, TOP + SIDE * (1 - y), RIGHT + SIDE * x, TOP + SIDE * (1 - y)));
      [[LEFT + SIDE * x, h], [LEFT + SIDE * y, h], [RIGHT + SIDE * x, TOP + SIDE * (1 - y)]].forEach(function (p) { out.push('<circle class="dot" r="4.5" cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '"/>'); });
      out.push(text("lab", LEFT - 30, 24, vi ? "nhiệt độ, °C" : "temperature, °C", "start"), text("lab", RIGHT - 30, 24, vi ? "% benzene trong hơi" : "% of benzene in the vapour", "start"));
      out.push(text("lab", LEFT + SIDE / 2, TOP + SIDE + 38, vi ? "% benzene" : "% of benzene"), text("lab", RIGHT + SIDE / 2, TOP + SIDE + 38, vi ? "% benzene trong chất lỏng" : "% of benzene in the liquid"));
      return out.join("");
    },
  };
})());
