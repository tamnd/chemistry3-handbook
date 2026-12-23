/* S14, chapter 5: twelve molecules between two plates. Their directions are twelve equal parts of the spread that heat and field
   give together (Boltzmann, in three dimensions), so more turning gives more order and never a full one. */
chbFigure("turn-in-a-field", (function () {
  var W = 420, H = 250, PLUS = "#BE123C", MINUS = "#1D4ED8";
  /* which of the twelve parts each molecule has, and to which side it is turned */
  var PART = [7, 2, 10, 4, 0, 9, 5, 11, 3, 8, 1, 6], SIDE = [1, -1, -1, 1, 1, 1, -1, 1, -1, -1, -1, 1];

  /* the cosine of the angle to the field, below which the part q of the molecules lies */
  function cosine(q, x) { return x === 0 ? 2 * q - 1 : 1 + Math.log(q + (1 - q) * Math.exp(-2 * x)) / x; }
  function plate(t, x, sign, on) {
    var hex = sign > 0 ? PLUS : MINUS, out = '<rect x="' + (x - 7) + '" y="24" width="14" height="196" fill="' + (on ? hex : "#6B7280") + '" fill-opacity="0.35" stroke="currentColor"/>';
    for (var k = 0; on && k < 6; k++) {
      out += '<text class="lab" text-anchor="middle" fill="' + hex + '" style="fill:color-mix(in srgb, ' + hex + ' 78%, var(--ink, #1a1a1a))" x="' + x + '" y="' + (48 + 32 * k) + '">' +
        (sign > 0 ? "+" : "\u2212") + "</text>";
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.x, order = x === 0 ? 0 : 1 / Math.tanh(x) - 1 / x;
      return { half: 100 / (1 + Math.exp(-x)), order: 100 * order, say: x === 0 ? "none" : x <= 2 ? "weak" : "strong" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + plate(t, 24, 1, v.x > 0) + plate(t, 396, -1, v.x > 0);
      PART.forEach(function (part, i) {
        var x = 84 + 84 * (i % 4), y = 56 + 66 * Math.floor(i / 4), c = cosine((part + 0.5) / 12, v.x), s = SIDE[i] * Math.sqrt(Math.max(0, 1 - c * c));
        out += '<circle cx="' + t.f2(x + 17 * c) + '" cy="' + t.f2(y - 17 * s) + '" r="8" fill="#ffffff" stroke="#1a1a1a"/>';
        out += '<circle cx="' + t.f2(x - 5 * c) + '" cy="' + t.f2(y + 5 * s) + '" r="14" fill="#5DB57A" stroke="#1a1a1a"/>';
      });
      return out;
    },
  };
})());
