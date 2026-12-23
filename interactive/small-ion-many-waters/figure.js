/* I1, chapter 5: a lithium ion with four water molecules and a larger ion with six, at one scale. The slider turns both. See figure.yaml. */
chbFigure("small-ion-many-waters", (function () {
  var W = 440, H = 290, K = 0.3, OX = 137, TILT = 0.42;
  var NAME = ["Li", "Na", "K", "Rb", "Cs"], HEX = ["#CBD2DA", "#B190FE", "#975FA4", "#CBD2DA", "#CBD2DA"], R = [68, 99, 134, 149, 177];
  var LESS = [0, 114.79, 197.64, 223, 248.03];
  var q = 1 / Math.sqrt(3), FOUR = [[q, q, q], [q, -q, -q], [-q, q, -q], [-q, -q, q]];
  var SIX = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];

  function turned(p, a) {
    var x = p[0] * Math.cos(a) + p[2] * Math.sin(a), z = p[2] * Math.cos(a) - p[0] * Math.sin(a);
    return [x, p[1] * Math.cos(TILT) - z * Math.sin(TILT), p[1] * Math.sin(TILT) + z * Math.cos(TILT)];
  }
  function ball(x, y, r, hex) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" style="fill:' + hex + ';stroke:#1a1a1a;stroke-width:1"/>'; }
  function word(x, y, s) { return '<text class="lab" text-anchor="middle" x="' + x + '" y="' + y + '">' + s + "</text>"; }
  function name(x, y, s) { return '<text class="lab" text-anchor="middle" x="' + x + '" y="' + (y + 4) + '" style="fill:#1a1a1a">' + s + "</text>"; }

  function crowd(cx, cy, i, a, t) {
    var far = R[i] + OX, parts = [{ z: 0, s: ball(cx, cy, K * R[i], HEX[i]) + name(cx, cy, NAME[i] + "⁺") }];
    (i ? SIX : FOUR).forEach(function (d, n) {
      var side = Math.abs(d[1]) > 0.9 ? [1, 0, 0] : [d[2], 0, -d[0]], len = Math.sqrt(side[0] * side[0] + side[2] * side[2]), o = turned(d, a);
      if (n % 2) side = [side[1], len, side[0] ? 0 : 0], len = 1;
      parts.push({ z: far * o[2], s: ball(cx + K * far * o[0], cy - K * far * o[1], 0.62 * K * OX, "#C30503") });
      [1, -1].forEach(function (g) {
        var h = turned([0, 1, 2].map(function (j) { return d[j] * (far + 59) + g * 76 * side[j] / len; }), a);
        parts.push({ z: h[2], s: ball(cx + K * h[0], cy - K * h[1], 11, "#FFFFFF") });
      });
    });
    parts.sort(function (p, s) { return p.z - s.z; });
    return parts.map(function (p) { return p.s; }).join("") + word(cx, H - 8, t.num(far, 0) + " pm");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { far: R[v.ion] + OX, less: LESS[v.ion], say: v.ion > 1 ? "far" : "near" }; },
    draw: function (v, m, t) {
      var a = v.turn * Math.PI / 180;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + crowd(98, 136, 0, a, t) + crowd(308, 136, v.ion, a, t);
    }
  };
})());
