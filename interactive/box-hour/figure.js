/* S2, chapter 7: one clear box with a cool lid, in four pictures. The places of the drops are those of figs/S2/_s2_07.py. */
chbFigure("box-hour", (function () {
  var SMALL = [[-1.45, 0.08], [-1.2, 0.07], [-0.93, 0.09], [-0.68, 0.07], [-0.42, 0.08], [-0.15, 0.09], [0.12, 0.07], [0.38, 0.08], [0.65, 0.09], [0.92, 0.07], [1.18, 0.08], [1.43, 0.08]];
  var JOINED = [[-1.3, 0.17], [-0.72, 0.09], [-0.3, 0.2], [0.28, 0.13], [0.8, 0.22], [1.38, 0.12]];
  var LEFT = JOINED.filter(function (d) { return d[1] < 0.2; });
  var DROPS = [[], SMALL, JOINED, LEFT], SAY = ["dry", "small", "large", "rain"];
  var S = 115, X = 270, Y = 292, WATER = "#A9DBF2", EDGE = "#4A9CC7";

  function x(u) { return (X + S * u).toFixed(1); }
  function y(u) { return (Y - S * u).toFixed(1); }

  function path(p, fill, line, w, open) {
    return '<path d="M' + p.map(function (q) { return x(q[0]) + " " + y(q[1]); }).join("L") + (open ? "" : "Z") + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + w + '"/>';
  }

  function hang(d) {                                          // a drop that hangs is flat at the lid and round under it
    var r = S * d[1];
    return '<path d="M' + x(d[0] - d[1]) + " " + y(2) + "A" + r.toFixed(1) + " " + (1.15 * r).toFixed(1) + " 0 0 0 " + x(d[0] + d[1]) + " " + y(2) + 'Z" fill="' + WATER + '" stroke="' + EDGE + '" stroke-width="1.8"/>'
      + '<ellipse cx="' + x(d[0] - 0.32 * d[1]) + '" cy="' + y(2 - 0.42 * d[1]) + '" rx="' + (0.17 * r).toFixed(1) + '" ry="' + (0.24 * r).toFixed(1) + '" fill="#FFFFFF"/>';
  }

  function arrow(u) {                                         // a dashed arrow: this way goes the water that nobody can see
    var p = [], i;
    for (i = 0; i <= 20; i += 1) p.push([u + 0.05 * Math.sin(0.314 * i), 0.7 + 0.045 * i]);
    return '<g stroke-dasharray="9 8">' + path(p, "none", EDGE, 4, true) + "</g>" + path([[u, 1.86], [u - 0.12, 1.62], [u + 0.12, 1.62]], EDGE, EDGE, 1);
  }

  return {
    view: "0 0 540 330",
    model: function (v) { return { drops: DROPS[Math.round(v.step) - 1].length, say: SAY[Math.round(v.step) - 1] }; },
    draw: function (v) {
      var k = Math.round(v.step), s = "";
      s += '<rect x="4" y="4" width="532" height="322" rx="12" fill="#FFF6E3" stroke="#C9B99C" stroke-width="1.5"/>';
      s += '<path d="M5 232H535V314A11 11 0 0 1 524 325H16A11 11 0 0 1 5 314Z" fill="#E9BE8A" stroke="none"/>';
      s += path([[-1.8, 2], [-1.62, 0], [1.62, 0], [1.8, 2]], "#FCEBAE", "none", 0);
      s += path([[-1.67, 0.55], [-1.62, 0], [1.62, 0], [1.67, 0.55]], WATER, "none", 0) + path([[-1.67, 0.55], [1.67, 0.55]], "none", EDGE, 3, true);
      if (k === 4) {
        s += '<g fill="none" stroke="#FFFFFF" stroke-width="2.5"><ellipse cx="' + x(-0.3) + '" cy="' + y(0.53) + '" rx="18" ry="6"/><ellipse cx="' + x(-0.3) + '" cy="' + y(0.53) + '" rx="39" ry="12"/></g>';
        s += '<circle cx="' + x(0.8) + '" cy="' + y(1.2) + '" r="21" fill="' + WATER + '" stroke="' + EDGE + '" stroke-width="2"/><ellipse cx="' + x(0.735) + '" cy="' + y(1.265) + '" rx="3.5" ry="5" fill="#FFFFFF"/>';
      }
      s += path([[-1.8, 2], [-1.62, 0], [1.62, 0], [1.8, 2]], "none", "#8A6A1E", 3.5, true);
      if (k === 1) s += [-0.9, 0, 0.9].map(arrow).join("");
      s += '<rect x="' + x(-1.95) + '" y="' + y(2.2) + '" width="' + (3.9 * S).toFixed(1) + '" height="' + (0.2 * S).toFixed(1) + '" rx="6" fill="#CFE3F5" stroke="#2F6DB5" stroke-width="3"/>';
      s += DROPS[k - 1].map(hang).join("");
      return '<g stroke-linejoin="round" stroke-linecap="round">' + s + "</g>";
    },
  };
})());
