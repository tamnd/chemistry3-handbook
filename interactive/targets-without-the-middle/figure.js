/* F3, chapter 4: four targets as sheets of white paper. The slider adds holes, the switch shows the rings. The holes are
   simulated with the generator x -> 16807 x mod 2147483647, which starts at 160, and the formula of Box and Muller. One
   ring is 1 g wide. The sheets lie in the order of the still picture figs/F3/f3-04-targets-without-the-middle.py. */
chbFigure("targets-without-the-middle", (function () {
  var W = 400, H = 330, READ = "#4C7391", MOST = 60, UNIT = 15;
  // The scatter and the bias of the sheet in g, and the place of the true value on the sheet.
  var SHEETS = [
    { s: 1.3, b: 0, x: 0.3, y: 0.2 }, { s: 0.3, b: 2, x: -2.4, y: -0.3 },
    { s: 1.3, b: 2, x: -1.7, y: 0.1 }, { s: 0.3, b: 0, x: 0.5, y: 0.6 }];
  var state = 160;

  function next() { state = (state * 16807) % 2147483647; return state / 2147483647; }
  SHEETS.forEach(function (q) {
    q.holes = [];
    while (q.holes.length < MOST) {
      var r = Math.sqrt(-2 * Math.log(next())), a = 2 * Math.PI * next();
      if (r < 2.6) q.holes.push([q.b + q.s * r * Math.cos(a), q.s * r * Math.sin(a)]);
    }
  });
  function scatter(q, n) {
    var i, m = 0, z = 0;
    for (i = 0; i < n; i++) m += q.holes[i][0] / n;
    for (i = 0; i < n; i++) z += Math.pow(q.holes[i][0] - m, 2);
    return Math.sqrt(z / (n - 1));
  }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { one: scatter(SHEETS[0], v.n), two: scatter(SHEETS[1], v.n), three: scatter(SHEETS[2], v.n),
        four: scatter(SHEETS[3], v.n), say: v.rings ? "shown" : v.n < 30 ? "hidden" : "more" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      SHEETS.forEach(function (q, i) {
        var left = i % 2 ? 208 : 12, top = i < 2 ? 22 : 186, w = 180, h = 136, x = left + w / 2 + q.x * UNIT, y = top + h / 2 - q.y * UNIT, r;
        out.push('<clipPath id="twm' + i + '"><rect x="' + left + '" y="' + top + '" width="' + w + '" height="' + h + '"/></clipPath>');
        out.push('<g clip-path="url(#twm' + i + ')">');
        if (v.rings) {
          for (r = 4; r > 0; r--) out.push('<circle class="ref" fill="none" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + r * UNIT + '"/>');
          out.push('<line class="axis" x1="' + t.f2(x - 5) + '" y1="' + t.f2(y) + '" x2="' + t.f2(x + 5) + '" y2="' + t.f2(y) + '"/>');
          out.push('<line class="axis" x1="' + t.f2(x) + '" y1="' + t.f2(y - 5) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y + 5) + '"/>');
        }
        q.holes.slice(0, v.n).forEach(function (p) {
          out.push('<circle cx="' + t.f2(x + p[0] * UNIT) + '" cy="' + t.f2(y - p[1] * UNIT) + '" r="2.6" style="' + ink("fill", READ) + '"/>');
        });
        out.push('</g><rect class="axis" fill="none" x="' + left + '" y="' + top + '" width="' + w + '" height="' + h + '"/>');
        out.push('<text class="lab" x="' + (left + w / 2) + '" y="' + (top - 7) + '" text-anchor="middle">' + (t.lang === "vi" ? "tờ " : "sheet ") + (i + 1) + "</text>");
      });
      return out.join("");
    },
  };
})());
