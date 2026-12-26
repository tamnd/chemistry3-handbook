/* M1, chapter 13: rubber that gets cold, its volume and its chains. The still twin is figs/M1/m1-13-volume-against-temperature.py. */
chbFigure("cool-the-chain", (function () {
  var W = 440, H = 290, X0 = 48, X1 = 262, Y0 = 236, Y1 = 40, LOW = 0.94, HIGH = 1.02, GLASS = -72, BX = 292, BY = 40, BW = 138, BH = 196;
  var BLUE = "#1D4ED8", BROWN = "#A16207", RED = "#BE123C", CHAINS = [];
  var PLACES = [[318, 72, 40], [402, 78, 150], [360, 120, -35], [318, 176, 110], [404, 160, 215], [366, 212, 15]];
  (function () {                                             // five bent chains from a fixed start; a chain turns back at the wall
    var now = 77, k, n, x, y, a, line;
    function draw() { now = (now * 16807) % 2147483647; return now / 2147483647; }
    for (k = 0; k < 5; k++) {
      x = BX + 20 + 98 * draw();
      y = BY + 20 + 156 * draw();
      a = 6.283 * draw();
      line = [];
      for (n = 0; n < 52; n++) {
        line.push(f1(x) + "," + f1(y));
        a += 1.1 * (draw() - 0.5);
        if (x + 14 * Math.cos(a) < BX + 8 || x + 14 * Math.cos(a) > BX + BW - 8) a = Math.PI - a;
        if (y + 14 * Math.sin(a) < BY + 8 || y + 14 * Math.sin(a) > BY + BH - 8) a = -a;
        x = Math.min(BX + BW - 8, Math.max(BX + 8, x + 6 * Math.cos(a)));
        y = Math.min(BY + BH - 8, Math.max(BY + 8, y + 6 * Math.sin(a)));
      }
      CHAINS.push(line.join(" "));
    }
  })();
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function volume(t) { return t > GLASS ? 1 + 0.00067 * t : 1 + 0.00067 * GLASS + 0.0002 * (t - GLASS); }
  function at(t, v) { return [X0 + (X1 - X0) * (t + 110) / 135, Y0 - (Y0 - Y1) * (v - LOW) / (HIGH - LOW)]; }
  function arrow(x, y, turn, long) {
    var u = Math.cos(turn * Math.PI / 180), w = Math.sin(turn * Math.PI / 180), h = Math.min(7, 0.55 * long), a = x + u * long / 2, b = y + w * long / 2;
    return '<line stroke-width="2" x1="' + f1(x - u * long / 2) + '" y1="' + f1(y - w * long / 2) + '" x2="' + f1(a - u * h / 2) + '" y2="' + f1(b - w * h / 2) + '" ' + ink("stroke", RED) + "/>" +
      '<polygon points="' + [[a, b], [a - u * h - w * h / 2, b - w * h + u * h / 2], [a - u * h + w * h / 2, b - w * h - u * h / 2]].map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") +
      '" ' + ink("fill", RED) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { volume: volume(v.cold), say: v.cold <= GLASS ? "still" : v.cold <= -45 ? "slow" : "soft" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p, long = 30 * (v.cold - GLASS) / (25 - GLASS);
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 6) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [-100, -72, -50, 0].forEach(function (x) { out.push(text("num", at(x, LOW)[0], Y0 + 15, t.num(x, 0))); });
      [0.94, 0.96, 0.98, 1, 1.02].forEach(function (y) { out.push(text("num", X0 - 6, at(0, y)[1] + 4, t.num(y, 2), "end")); });
      out.push(text("lab", 8, 18, vi ? "thể tích, lấy 1 ở 0 °C" : "volume, with 1 at 0 °C", "start"));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 34, vi ? "nhiệt độ, °C" : "temperature, °C"));
      p = [at(-110, volume(-110)), at(GLASS, volume(GLASS)), at(25, volume(25))];
      out.push('<line class="axis" stroke-dasharray="3 3" x1="' + f1(p[1][0]) + '" y1="' + Y0 + '" x2="' + f1(p[1][0]) + '" y2="' + f1(p[1][1]) + '"/>');
      out.push('<polyline fill="none" stroke-width="2.2" points="' + p.map(function (z) { return f1(z[0]) + "," + f1(z[1]); }).join(" ") + '" ' + ink("stroke", BROWN) + "/>");
      p = at(v.cold, m.volume);
      out.push('<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="5" ' + ink("fill", BLUE) + "/>");
      out.push('<rect class="axis" fill="none" x="' + BX + '" y="' + BY + '" width="' + BW + '" height="' + BH + '" rx="6"/>');
      out.push(text("lab", BX + BW / 2, 18, vi ? "các mạch" : "the chains"));
      CHAINS.forEach(function (line) { out.push('<polyline fill="none" stroke-width="1.5" points="' + line + '" ' + ink("stroke", BROWN) + "/>"); });
      if (long > 1) PLACES.forEach(function (q) { out.push(arrow(q[0], q[1], q[2], long)); });
      return out.join("");
    },
  };
})());
