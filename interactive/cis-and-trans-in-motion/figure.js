/* I3, chapter 3: four carbon monoxide and two other neighbours, and the four patterns in which they swing. See figure.yaml. */
chbFigure("cis-and-trans-in-motion", (function () {
  var W = 480, H = 330, RED = "#BE123C", BLUE = "#1D4ED8", GREY = "#7B8797", INK = "#1F2328", X = 170, Y = 160;
  // the springs of the model, in squares of a band: fitted to 1934 and 1835, as in data/I3/f7-band-counts
  var PULL = (1934 * 1934 - 1835 * 1835) / 3, NEAR = 1835 * 1835 + PULL, ACROSS = 1.02 * NEAR;
  var WAYS = [["back", [-1, 0, 0]], ["left", [0, -1, 0]], ["up", [0, 0, 1]], ["down", [0, 0, -1]], ["right", [0, 1, 0]], ["front", [1, 0, 0]]];
  var D = Math.SQRT1_2;

  function pattern(cis, k) {                                    // the share of each carbon monoxide, and the square of the band
    if (!cis) {
      return [[{ front: 0.5, back: 0.5, left: 0.5, right: 0.5 }, ACROSS + 4 * PULL], [{ front: -0.5, back: -0.5, left: 0.5, right: 0.5 }, ACROSS],
        [{ left: -D, right: D }, ACROSS - 2 * PULL], [{ front: D, back: -D }, ACROSS - 2 * PULL]][k - 1];
    }
    if (k === 3) return [{ front: -D, right: D }, NEAR - PULL];
    if (k === 4) return [{ up: D, down: -D }, ACROSS - 2 * PULL];
    // the pair in step and the two singles in step pull at each other with 2 PULL, and they mix
    var a = ACROSS + 2 * PULL, b = NEAR + PULL, turn = 0.5 * Math.atan2(4 * PULL, a - b), c = Math.cos(turn) * D, s = Math.sin(turn) * D;
    var q = Math.sqrt((a - b) * (a - b) / 4 + 4 * PULL * PULL);
    return k === 1 ? [{ up: c, down: c, front: s, right: s }, (a + b) / 2 + q] : [{ up: -s, down: -s, front: c, right: c }, (a + b) / 2 - q];
  }
  function sum(swing) {
    return [0, 1, 2].map(function (i) { return WAYS.reduce(function (s, w) { return s + (swing[w[0]] || 0) * w[1][i]; }, 0); });
  }
  function flat(p) { return [p[1] - 0.6 * p[0], -p[2] + 0.5 * p[0]]; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pattern(v.shape === 1, v.pattern), e = sum(p[0]), s = e[0] * e[0] + e[1] * e[1] + e[2] * e[2];
      return { strength: s < 1e-12 ? 0 : s, band: Math.sqrt(p[1]), say: v.shape === 0 ? (v.pattern < 3 ? "cancel" : "pair") : ["loan", "singles", "against", "across"][v.pattern - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = t.f2, cis = v.shape === 1, p = pattern(cis, v.pattern)[0], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var sides = cis ? ["up", "down", "front", "right"] : ["front", "back", "left", "right"], e = flat(sum(p));
      function word(x, y, s, style, side) { out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (style || "") + '">' + s + "</text>"); }
      function arrow(x, y, dx, dy, wide) {
        var n = Math.hypot(dx, dy), h = 3 * wide + 3;
        if (n < 2) return;
        var ux = dx / n, uy = dy / n, bx = x + dx - h * ux, by = y + dy - h * uy;
        if (n > h) out.push('<line x1="' + f(x) + '" y1="' + f(y) + '" x2="' + f(bx) + '" y2="' + f(by) + '" style="stroke:' + RED + ";stroke-width:" + wide + '"/>');
        else { bx = x; by = y; }
        out.push('<path d="M' + f(x + dx) + " " + f(y + dy) + "L" + f(bx - uy * h * 0.45) + " " + f(by + ux * h * 0.45) + "L" + f(bx + uy * h * 0.45) + " " + f(by - ux * h * 0.45) + 'Z" style="fill:' + RED + '"/>');
      }
      function ball(x, y, r, fill, edge, s, ink) {
        out.push('<circle cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '" style="fill:' + fill + ";stroke:" + edge + ';stroke-width:1.5"/><text x="' + f(x) + '" y="' + f(y + 4.5) +
          '" text-anchor="middle" style="font-size:12px;fill:' + (ink || INK) + '">' + s + "</text>");
      }
      WAYS.forEach(function (w) {
        var u = flat(w[1]), a = (p[w[0]] || 0) * v.swing, has = sides.indexOf(w[0]) >= 0, long = 88 + 17 * a, n = Math.hypot(u[0], u[1]);
        if (w[0] === "front") ball(X, Y, 19, "#CBD5E1", "#334155", "M");
        var from = w[0] === "front" ? 20 / n : 0;
        out.push('<line x1="' + f(X + from * u[0]) + '" y1="' + f(Y + from * u[1]) + '" x2="' + f(X + (has ? long : 58) * u[0]) + '" y2="' + f(Y + (has ? long : 58) * u[1]) + '" style="stroke:' + GREY + ';stroke-width:3"/>');
        if (!has) { ball(X + 58 * u[0], Y + 58 * u[1], 13, "#FFFFFF", "#334155", "L"); return; }
        ball(X + 52 * u[0], Y + 52 * u[1], 11, "#C3CBD5", "#64748B", "C");
        ball(X + long * u[0], Y + long * u[1], 12, "#EFBFA8", "#C2410C", "O");
        var s = 46 * Math.abs(a), g = long + 17 / n;
        if (a > 0) arrow(X + g * u[0], Y + g * u[1], s * u[0], s * u[1], 2.5);
        else arrow(X + (g + s) * u[0], Y + (g + s) * u[1], -s * u[0], -s * u[1], 2.5);
      });
      word(20, 28, cis ? "cis" : "trans", "font-weight:700;font-style:italic", "start");
      word(390, 74, vi ? "tổng các mũi tên" : "sum of the arrows");
      if (m.strength > 0) arrow(390 - 36 * e[0] * v.swing, 150 - 36 * e[1] * v.swing, 72 * e[0] * v.swing, 72 * e[1] * v.swing, 5);
      if (m.strength === 0 || v.swing === 0) out.push('<circle cx="390" cy="150" r="4" style="fill:' + RED + '"/>');
      word(390, 250, m.strength > 0 ? (vi ? "vạch ở " : "band at ") + Math.round(m.band) : (vi ? "không có vạch" : "no band"), "font-weight:700;fill:" + BLUE);
      word(390, 272, (vi ? "cường độ " : "strength ") + f(m.strength));
      return decimals(out.join(""), t);
    },
  };
})());
