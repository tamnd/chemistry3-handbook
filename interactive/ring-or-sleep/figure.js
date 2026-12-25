/* A1, chapter 14: how long a control chart waits before it rings, without a fault and after a shift, against the place of its limits; see figure.yaml. */
chbFigure("ring-or-sleep", (function () {
  var W = 440, H = 270, LEFT = 52, RIGHT = 330, TOP = 30, LOW = 222, FALSE = "#6B7280", TRUE = "#BE123C";

  function X(limit) { return LEFT + (RIGHT - LEFT) * (limit - 1.5) / 2.5; }
  function Y(power) { return LOW - (LOW - TOP) * power / 4.4; }
  // The part of a bell that lies above x standard deviations: a series near the middle, a chain of fractions far out.
  function above(x) {
    if (x < 0) return 1 - above(-x);
    var high = Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI), k, sum = x, term = x, low = x;
    if (x > 3) {
      for (k = 80; k > 0; k--) low = x + k / low;
      return high / low;
    }
    for (k = 1; k < 80; k++) { term *= x * x / (2 * k + 1); sum += term; }
    return 0.5 - high * sum;
  }
  function days(limit, shift) { return 1 / (above(limit + shift) + above(limit - shift)); }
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
      return { rest: days(v.limit, 0), fault: days(v.limit, v.shift), say: v.shift === 0 ? "same" : v.limit < 2.5 ? "rings" : v.limit <= 3.4 ? "middle" : "sleeps" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, calm = [], bad = [];
      out.push(tick(LEFT, TOP - 6, LEFT, LOW), tick(LEFT, LOW, RIGHT + 6, LOW));
      for (k = 0; k <= 4; k++) out.push(tick(LEFT - 4, Y(k), LEFT, Y(k)), word(LEFT - 8, Y(k) + 4, String(Math.pow(10, k)), "end"));
      for (k = 1.5; k <= 4; k += 0.5) out.push(tick(X(k), LOW, X(k), LOW + 4), word(X(k), LOW + 18, t.num(k, 1)));
      out.push(word(LEFT + 6, 16, vi ? "số ngày đến lúc báo động, trung bình" : "days until it rings, on average", "start"));
      out.push(word(RIGHT, LOW + 38, vi ? "giới hạn cách đường giữa bao nhiêu s" : "limits at so many s from the middle", "end"));
      for (k = 0; k <= 50; k++) {
        calm.push([1.5 + k / 20, Math.log(days(1.5 + k / 20, 0)) / Math.LN10]);
        bad.push([1.5 + k / 20, Math.log(days(1.5 + k / 20, v.shift)) / Math.LN10]);
      }
      out.push('<line class="axis" stroke-dasharray="3 3" x1="' + X(v.limit).toFixed(1) + '" y1="' + TOP + '" x2="' + X(v.limit).toFixed(1) + '" y2="' + LOW + '"/>');
      out.push(path(calm, FALSE, 2.6), path(bad, TRUE, 2.6, v.shift === 0));
      out.push(spot(v.limit, Math.log(m.rest) / Math.LN10, FALSE), spot(v.limit, Math.log(m.fault) / Math.LN10, TRUE));
      var a = Y(calm[50][1]) + 4, b = Math.max(Y(bad[50][1]) + 4, a + 36);
      out.push(word(RIGHT + 10, a, vi ? "báo động giả" : "false alarm", "start", FALSE));
      out.push(word(RIGHT + 10, b, vi ? "độ dịch thật" : "true shift", "start", TRUE));
      return out.join("");
    },
  };
})());
