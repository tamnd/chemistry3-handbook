/* P6, chapter 7: fifty molecules of iodine at a temperature and a pressure of the reader's choice, and how many of them are split;
   see figure.yaml. The sum of the molecule goes over the levels v of its bond, with the short formula for the turning. */
chbFigure("heat-the-iodine", (function () {
  var W = 440, H = 270, KB = 1.380649e-23, HP = 6.62607015e-34, NA = 6.02214076e23, U = 1.66053906892e-27, C = 2.99792458e10;
  var CM = HP * C / KB, R = KB * NA, BOND = 148822, MASS = 126.90, WE = 214.502, WX = 0.6147, BE = 0.037372, AL = 0.0001138;
  var WAY = "#1D4ED8", MANY = "#B45309", GREY = "#6B7280", order = [], shift = [];
  (function () {                                       // the order of splitting and the small shifts, always the same
    var x = 7919, i, j, k;
    function draw(m) { x = x * 48271 % 2147483647; return Math.floor(m * x / 2147483647); }
    for (i = 0; i < 10; i++) draw(2);
    for (i = 0; i < 50; i++) { order.push(i); shift.push([draw(100) / 100, draw(100) / 100, draw(180)]); }
    for (i = 49; i > 0; i--) { j = draw(i + 1); k = order[i]; order[i] = order[j]; order[j] = k; }
  })();
  function room(mass, T) {
    var l = HP / Math.sqrt(2 * Math.PI * mass * U * KB * T);
    return KB * T / 1e5 / (l * l * l);
  }
  function molecule(T) {
    var v, g, b, last = -1, q = 0;
    for (v = 0; v < 60; v++) {
      g = WE * v - WX * v * (v + 1);
      b = BE - AL * (v + 0.5);
      if (g <= last || g * CM / T > 60) break;
      last = g;
      q += Math.exp(-g * CM / T) * (T / (CM * b) + 1 / 3) / 2;
    }
    return room(2 * MASS, T) * q;
  }
  function ball(x, y, color, k) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6" fill="' + color + '" fill-opacity="' + k + '" stroke="' + color + '" stroke-width="1.2"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var atom = 4 * room(MASS, v.T), k = atom * atom / molecule(v.T) * Math.exp(-BOND / (R * v.T)), x = Math.sqrt(k / (k + 4 * v.p));
      return { share: 100 * x, K: k, price: BOND / (R * v.T), split: Math.round(50 * x), say: x < 0.1 ? "whole" : x < 0.9 ? "both" : "atoms" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, x, y, a, dx, dy;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="20" y="34" width="400" height="200" fill="none" stroke="' + GREY + '" stroke-width="1.6"/>');
      for (i = 0; i < 50; i++) {
        x = 42 + 39.6 * (i % 10) + 6 * (shift[i][0] - 0.5);
        y = 54 + 40 * Math.floor(i / 10) + 8 * (shift[i][1] - 0.5);
        a = shift[i][2] * Math.PI / 180;
        if (order.indexOf(i) < m.split) {
          dx = 10.5;
          dy = 10 * Math.sin(2 * a);
          out.push(ball(x - dx, y - dy, MANY, 0.75), ball(x + dx, y + dy, MANY, 0.75));
        } else {
          dx = 5 * Math.cos(a);
          dy = 5 * Math.sin(a);
          out.push(ball(x - dx, y - dy, WAY, 0.25), ball(x + dx, y + dy, WAY, 0.25));
        }
      }
      out.push('<text class="lab" x="20" y="22" text-anchor="start">' + (vi ? "50 phân tử lúc đầu" : "50 molecules at the start") + "</text>");
      out.push('<text class="lab" x="420" y="22" text-anchor="end">' + v.T + " K</text>");
      out.push('<text class="lab" x="20" y="256" text-anchor="start" style="fill:' + MANY + '">' + (vi ? m.split + " phân tử đã tách" : m.split + " split") + "</text>");
      out.push('<text class="lab" x="420" y="256" text-anchor="end" style="fill:' + WAY + '">' + (vi ? 50 - m.split + " phân tử còn nguyên" : 50 - m.split + " whole") + "</text>");
      return out.join("");
    }
  };
})());
