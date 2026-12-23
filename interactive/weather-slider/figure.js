/* A1, chapter 3: the mass of four white powders after some days in the open, against the humidity of the room; see figure.yaml. */
chbFigure("weather-slider", (function () {
  var W = 440, H = 270, LEFT = 44, RIGHT = 330, TOP = 30, LOW = 222, SODA = "#B45309", SALT = "#1D4ED8", SUGAR = "#86198F", STILL = "#6B7280";
  var START = 5, END = 5 * (105.99 + 18.015) / 286.14, SPEED = 0.00992, DRINK = 0.012;      // g, g, g per day and percent (the two speeds are invented)

  function X(h) { return LEFT + (RIGHT - LEFT) * (h - 20) / 75; }
  function Y(g) { return LOW - (LOW - TOP) * (g - 1.5) / 7; }
  function soda(h, days) { return Math.max(END, START - SPEED * days * Math.max(69 - h, 0)); }
  function drinks(h, limit, days) { return START + DRINK * days * Math.max(h - limit, 0); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function path(points, colour, w, dash) {
    return '<path fill="none" stroke-linejoin="round" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + ' style="' + ink("stroke", colour) + '" d="M' +
      points.map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L") + '"/>';
  }
  function spot(x, y, colour) { return '<circle cx="' + X(x).toFixed(1) + '" cy="' + Y(y).toFixed(1) + '" r="4.5" style="' + ink("fill", colour) + '"/>'; }
  function word(x, y, s, side, colour) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function tick(a, b, c, d) { return '<line class="axis" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = { soda: soda(v.humidity, v.days), salt: drinks(v.humidity, 75, v.days), sugar: drinks(v.humidity, 85, v.days) };
      m.say = v.days === 0 ? "first" : v.humidity < 69 ? (m.soda <= END ? "ready" : "gives") : v.humidity <= 75 ? "calm" : v.humidity <= 85 ? "one" : "two";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", h = v.humidity, d = v.days, k;
      out.push(tick(LEFT, TOP - 6, LEFT, LOW), tick(LEFT, LOW, RIGHT + 6, LOW));
      for (k = 2; k <= 8; k++) out.push(tick(LEFT - 4, Y(k), LEFT, Y(k)), word(LEFT - 8, Y(k) + 4, String(k), "end"));
      for (k = 20; k <= 90; k += 10) out.push(tick(X(k), LOW, X(k), LOW + 4), word(X(k), LOW + 18, String(k)));
      out.push(word(LEFT + 6, 16, vi ? "khối lượng, g" : "mass, g", "start"), word(RIGHT, LOW + 38, vi ? "độ ẩm của phòng, %" : "humidity of the room, %", "end"));
      out.push('<line class="axis" stroke-dasharray="3 3" x1="' + X(h).toFixed(1) + '" y1="' + TOP + '" x2="' + X(h).toFixed(1) + '" y2="' + LOW + '"/>');
      var dry = d === 0 ? 20 : Math.max(20, 69 - (START - END) / (SPEED * d));
      out.push(path([[20, START], [95, START]], STILL, 1.6), path([[20, soda(20, d)], [dry, soda(dry, d)], [69, START], [95, START]], SODA, 2.6));
      out.push(path([[75, START], [95, drinks(95, 75, d)]], SALT, 2.4), path([[85, START], [95, drinks(95, 85, d)]], SUGAR, 2.4, true));
      out.push(spot(h, m.sugar, SUGAR), spot(h, m.salt, SALT), spot(h, m.soda, SODA));
      var end = d > 4 ? [Y(drinks(95, 75, d)) + 4, Y(drinks(95, 85, d)) + 4, Y(START) + 6] : [Y(START) - 26, Y(START) - 10, Y(START) + 6];
      out.push(word(RIGHT + 8, end[0], vi ? "muối ăn" : "table salt", "start", SALT), word(RIGHT + 8, end[1], vi ? "đường" : "sugar", "start", SUGAR));
      out.push(word(RIGHT + 8, end[2], vi ? "baking soda" : "baking soda", "start", STILL), word(RIGHT + 8, end[2] + 17, vi ? "soda giặt" : "washing soda", "start", SODA));
      return out.join("");
    },
  };
})());
