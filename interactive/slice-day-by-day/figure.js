/* S2, chapter 10: a slice of apple on its line, once a day. The slice is slice_of() of figs/S2/_s2_10.py, and `dry` goes through the same
   five steps as in the still picture. */
chbFigure("slice-day-by-day", (function () {
  var DRY = [0, 0.4, 0.65, 0.85, 1], SAY = ["one", "two", "three", "four", "five"];
  var CX = 190, CY = 173, R = 145;

  function size(n) { return 1 - 0.27 * DRY[n - 1]; }

  function mix(p, q, k) {                                    // the colour between p and q
    return "rgb(" + p.map(function (a, i) { return Math.round(a + k * (q[i] - a)); }).join(",") + ")";
  }

  function ring(radius) {                                    // a closed line; radius(t) is in units of the fresh slice
    var d = "";
    for (var k = 0; k < 120; k += 1) {
      var t = Math.PI * k / 60, r = R * radius(t);
      d += (k ? "L" : "M") + (CX + r * Math.cos(t)).toFixed(1) + " " + (CY - r * Math.sin(t)).toFixed(1);
    }
    return d + "Z";
  }

  function shape(d, fill, line, w) {
    return '<path d="' + d + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + w + '"/>';
  }

  return {
    view: "0 0 540 346",
    model: function (v) {
      var n = Math.round(v.day);
      return { day: n, size: size(n), say: SAY[n - 1] };
    },
    draw: function (v) {
      var n = Math.round(v.day), dry = DRY[n - 1], q = size(n), k;
      function edge(t) { return q * (1 + 0.035 * dry * Math.sin(7 * t) + 0.02 * dry * Math.sin(4 * t + 1)); }
      var s = '<rect x="4" y="4" width="372" height="338" rx="12" fill="#FFFFFF" stroke="#8C96A3" stroke-width="2"/>';
      s += shape(ring(function () { return 1.05; }), "none", "#3B4A6B", 4);
      s += shape(ring(edge), mix([216, 57, 47], [148, 52, 42], dry), "#23262E", 2);
      s += shape(ring(function (t) { return 0.91 * edge(t); }), mix([251, 241, 206], [221, 184, 120], dry), "none", 0);
      s += shape(ring(function (t) { return 0.24 * (1 - 0.15 * dry) * (1 + 0.18 * Math.cos(5 * t)); }), "#FFFFFF", mix([201, 169, 104], [138, 106, 58], dry), 2);
      for (k = 0; dry && k < 8; k += 1) {
        var u = Math.PI * (45 * k + 12) / 180, e = R * (0.5 + 0.1 * dry);
        s += shape("M" + (CX + 0.42 * R * Math.cos(u)).toFixed(1) + " " + (CY - 0.42 * R * Math.sin(u)).toFixed(1) + "L" + (CX + e * Math.cos(u + 0.12)).toFixed(1) + " " + (CY - e * Math.sin(u + 0.12)).toFixed(1), "none", "#A97F45", 2);
      }
      for (k = 1; k <= 5; k += 1) {                          // a leaf of a calendar for each day; the day of now is yellow
        var y = 4 + 68 * (k - 1);
        s += '<rect x="420" y="' + y + '" width="80" height="60" rx="8" fill="' + (k === n ? "#F6C34C" : "#FFFFFF") + '" stroke="#23262E" stroke-width="' + (k === n ? 3 : 1.5) + '"/>';
        s += '<text x="460" y="' + (y + 40) + '" text-anchor="middle" font-size="28" font-weight="700" fill="#23262E">' + k + "</text>";
      }
      return '<g stroke-linejoin="round" stroke-linecap="round">' + s + "</g>";
    },
  };
})());
