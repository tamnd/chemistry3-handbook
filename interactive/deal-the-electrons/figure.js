/* I1, chapter 7: outer electrons laid on the links of X2Hn, pair by pair. See figure.yaml. */
chbFigure("deal-the-electrons", (function () {
  var W = 440, H = 240, DOT = "#1D4ED8", MARK = "#0F6868", Y = 104, LEFT = 165, RIGHT = 275, LONG = 78;
  var ARMS = { 1: [180], 2: [130, 230], 3: [90, 180, 270] };
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function plan(v) {
    var n = v.hydrogens / 2, ends = [];
    [[LEFT, 1], [RIGHT, -1]].forEach(function (s) {
      ARMS[n].forEach(function (a) {
        var r = a * Math.PI / 180;
        ends.push([[s[0], Y], [s[0] + s[1] * LONG * Math.cos(r), Y - LONG * Math.sin(r)]]);
      });
    });
    return ends.concat([[[LEFT, Y], [RIGHT, Y]]]);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var electrons = 2 * (v.atom ? 4 : 3) + v.hydrogens, pairs = electrons / 2, links = v.hydrogens + 1, laid = Math.min(v.laid, pairs);
      var bare = Math.max(0, links - laid);
      return { electrons: electrons, links: links, hand: pairs - laid, bare: bare, say: laid < pairs ? "deal" : bare ? "short" : pairs > links ? "over" : "exact" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], links = plan(v), laid = (m.electrons / 2) - m.hand, f2 = t.f2, i;
      function dot(x, y) { out.push('<circle cx="' + f2(x) + '" cy="' + f2(y) + '" r="4.2" style="stroke:none;' + ink("fill", DOT) + '"/>'); }
      function atom(p, s, r) {
        out.push('<circle class="bg" cx="' + f2(p[0]) + '" cy="' + f2(p[1]) + '" r="' + r + '" style="stroke:currentColor;stroke-width:1.2"/>');
        out.push('<text class="lab" x="' + f2(p[0]) + '" y="' + f2(p[1] + 4.5) + '" text-anchor="middle">' + s + "</text>");
      }
      links.forEach(function (b, k) {
        var full = k < laid, p = b[0], q = b[1], n = links.length, on = !full ? 0 : k === n - 1 ? 1 + Math.max(0, laid - n) : 1;
        out.push('<line x1="' + f2(p[0]) + '" y1="' + f2(p[1]) + '" x2="' + f2(q[0]) + '" y2="' + f2(q[1]) + '" style="stroke-width:' + (full ? 2 : 1.4) + (full ? ";" + ink("stroke", MARK) : ";stroke:currentColor;stroke-dasharray:4 5") + '"/>');
        var d = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / d, (q[1] - p[1]) / d], c = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], j, s;
        for (j = 0; j < on; j++) for (s = -1; s < 2; s += 2) {
          var along = (j - (on - 1) / 2) * 15 + (k < n - 1 ? 4 : 0);
          dot(c[0] + along * u[0] - s * 7 * u[1], c[1] + along * u[1] + s * 7 * u[0]);
        }
      });
      links.slice(0, -1).forEach(function (b) { atom(b[1], "H", 13); });
      atom([LEFT, Y], v.atom ? "C" : "B", 18);
      atom([RIGHT, Y], v.atom ? "C" : "B", 18);
      out.push('<text class="lab" x="14" y="' + (H - 13) + '">' + (t.lang === "vi" ? "trên tay" : "in your hand") + "</text>");
      for (i = 0; i < m.hand; i++) { dot(118 + 34 * i, H - 17); dot(130 + 34 * i, H - 17); }
      return out.join("");
    }
  };
})());
