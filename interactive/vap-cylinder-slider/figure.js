/* T1, chapter 6: two bottles of 50 L at 25 °C, the ideal gas and methane; see figure.yaml. Each ball stands for 10 mol. */
chbFigure("vap-cylinder-slider", (function () {
  /* pV/(nRT) of methane at 25 °C up to 400 bar: our own polynomial in the pressure in units of 100 bar, fitted to the NIST Chemistry WebBook (refs/nistgasesz2026.yaml). It differs from it by less than 0.0004. */
  var Z = [-0.177211623, 0.039401287, -0.060461617, 0.081042799, -0.039435252, 0.009303365, -0.001082069, 4.9556e-05];
  function factor(p) { return Z.reduce(function (sum, a, k) { return sum + a * Math.pow(p / 100, k + 1); }, 1); }
  var W = 460, H = 262, GREY = "#6B7280", RED = "#C2255C", RT = 0.08314462618 * 298.15, VOLUME = 50;
  /* Ninety places in ten rows of nine, each a little off its middle, in an order from the line s -> 16807 s mod 2147483647 that starts at 11. */
  var AT = (function () {
    var s = 11, p = [];
    function next() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (var i = 0; i < 9; i++) for (var j = 0; j < 10; j++) p.push([17 + 15.6 * i + 4 * (next() - 0.5), 17 + 16 * j + 4 * (next() - 0.5)]);
    for (var k = p.length - 1; k > 0; k--) { var m = Math.floor(next() * (k + 1)), q = p[k]; p[k] = p[m]; p[m] = q; }
    return p;
  })();
  function text(x, y, s, colour) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="middle"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
  function bottle(x, n, colour) {
    var out = '<path d="M' + (x + 62) + ' 44V32H' + (x + 96) + 'V44" fill="none" stroke="#9AA3AF" stroke-width="3"/><rect x="' + x + '" y="44" width="158" height="178" rx="26" fill="none" stroke="#9AA3AF" stroke-width="4"/>';
    for (var k = 0; k < Math.round(n / 10); k++) out += '<circle cx="' + (x + AT[k][0]).toFixed(1) + '" cy="' + (44 + AT[k][1]).toFixed(1) + '" r="5" fill="' + colour + '" fill-opacity="0.35" stroke="' + colour + '" stroke-width="1.2"/>';
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = factor(v.p), n = v.p * VOLUME / RT;
      return { ideal: n, real: n / z, z: z, say: z >= 1 ? "behind" : v.p <= 160 ? "away" : "back" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += text(119, 20, vi ? "định luật đơn giản" : "the simple law") + text(341, 20, vi ? "methane" : "methane", RED);
      out += bottle(40, m.ideal, GREY) + bottle(262, m.real, RED);
      return out + text(119, 244, t.num(m.ideal, 0) + " mol") + text(341, 244, t.num(m.real, 0) + " mol", RED);
    },
  };
})());
