/* E1, chapter 6: the temperature of a coated pan of aluminium on the heat, with or without water, and the time until 260 degrees. The heat goes
   into the metal and the water, then into steam, then into the metal alone; the floor, 24 cm wide, loses 20 W for each square metre and degree. */
chbFigure("empty-pan-clock", (function () {
  var W = 400, H = 236, X0 = 40, X1 = 384, Y0 = 190, Y1 = 26, TOP = 350, LIMIT = 260, RED = "#DC2626", BLUE = "#0284C7";
  var HEAT = 0.958, WATER = 0.00419, STEAM = 2.257, LOSS = 20 * Math.PI * 0.12 * 0.12 / 1000;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }

  /* The three times in seconds: until 100 degrees, until the last water is steam, and from there to the limit. */
  function stages(v) {
    var pan = HEAT * v.mass, all = pan + WATER * v.water, at100 = v.power - 80 * LOSS;
    return { warm: -all / LOSS * Math.log(1 - 80 * LOSS / v.power), boil: STEAM * v.water / at100, climb: -pan / LOSS * Math.log((v.power - (LIMIT - 20) * LOSS) / at100) };
  }

  function degrees(v, s, time) {
    var all = HEAT * v.mass + WATER * v.water;
    if (time <= s.warm) return 20 + v.power / LOSS * (1 - Math.exp(-LOSS * time / all));
    if (time <= s.warm + s.boil) return 100;
    var end = 20 + v.power / LOSS;
    return end - (end - 100) * Math.exp(-LOSS * (time - s.warm - s.boil) / (HEAT * v.mass));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = stages(v), time = s.warm + s.boil + s.climb;
      return { time: time, wait: s.boil, say: v.water ? "water" : time < 120 ? "short" : "empty" };
    },
    draw: function (v, m, t) {
      var s = stages(v), vi = t.lang === "vi", end = [200, 400, 800, 1600, 3200, 6400].filter(function (e) { return e > 1.12 * m.time; })[0], k, pts = [];
      var X = function (a) { return X0 + (X1 - X0) * a / end; }, Y = function (d) { return Y0 - (Y0 - Y1) * d / TOP; };
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0, 100, 200, 300].forEach(function (d) { out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(d)) + '" y2="' + t.f2(Y(d)) + '"/>', text("num", X0 - 6, Y(d) + 3.5, d, "end")); });
      for (k = 0; k <= 4; k++) out.push('<line class="tick" x1="' + t.f2(X(end * k / 4)) + '" x2="' + t.f2(X(end * k / 4)) + '" y1="' + Y0 + '" y2="' + (Y0 + 4) + '"/>', text("num", X(end * k / 4), Y0 + 16, end * k / 4));
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>', '<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + (Y1 - 6) + '"/>');
      out.push('<line stroke-width="1.6" stroke-dasharray="6 4" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(LIMIT)) + '" y2="' + t.f2(Y(LIMIT)) + '" style="' + ink("stroke", RED) + '"/>');
      for (k = 0; k <= 400; k++) {
        var d = degrees(v, s, end * k / 400);
        if (d > TOP) break;
        pts.push(t.f2(X(end * k / 400)) + "," + t.f2(Y(d)));
      }
      out.push('<polyline fill="none" stroke-width="2.4" points="' + pts.join(" ") + '" style="' + ink("stroke", v.water ? BLUE : RED) + '"/>');
      out.push('<circle r="4" cx="' + t.f2(X(m.time)) + '" cy="' + t.f2(Y(LIMIT)) + '" style="' + ink("fill", RED) + '"/>');
      out.push(text("lab", X(m.time) + 8, Y(LIMIT) + 17, Math.round(m.time) + " s", X(m.time) > 350 ? "end" : "start"));
      out.push(text("lab", X0 + 6, Y1 - 8, "°C", "start"), text("lab", X0 + 6, Y(LIMIT) - 6, "260 °C", "start"), text("lab", (X0 + X1) / 2, H - 8, vi ? "thời gian trên bếp, giây" : "time on the heat, seconds"));
      return out.join("");
    },
  };
})());
