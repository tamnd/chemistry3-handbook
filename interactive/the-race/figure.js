/* A2, chapter 2: four ions with one charge start at the same moment on a track of one metre. The marks below the tracks are the arrivals.
   The still twin is figs/A2/a2-02-the-race.py. */
chbFigure("the-race", (function () {
  var U = 1.66053906892e-27, E = 1.602176634e-19, MASSES = [43, 44, 45, 58], X0 = 70, X1 = 490, Y0 = 26, STEP = 38, AXIS = 262, END = 18;
  var MASS = "#B45309", GREY = "#6B7280", INK = "#1a1a1a";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function time(m, volts) { return 1e6 * Math.sqrt(m * U / (2 * E * volts)); }           // microseconds for one metre and one charge
  function line(x, y, x2, y2, hex, wide, more) {
    return "<line " + (more || "") + ' x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + "/>";
  }
  function text(x, y, words, hex, side) {
    return '<text class="lab" font-size="12" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" ' + ink("fill", hex) + ">" + words + "</text>";
  }

  return {
    view: "0 0 540 300",
    model: function (v) {
      var t = MASSES.map(function (m) { return time(m, v.voltage); });
      var n = t.filter(function (x) { return x <= v.moment; }).length;
      return { first: t[0], second: t[1], last: t[3], gap: 1000 * (t[1] - t[0]), n: n, say: v.moment === 0 ? "start" : n === 0 ? "run" : n < 4 ? "some" : "all" };
    },
    draw: function (v) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="300"/>'], k;
      function at(t) { return X0 + (X1 - X0) * t / END; }
      out.push(line(X0, 10, X0, Y0 + 3 * STEP + 16, INK, 2));
      out.push(line(X1, 10, X1, Y0 + 3 * STEP + 16, INK, 4));
      MASSES.forEach(function (m, i) {
        var y = Y0 + i * STEP, t = time(m, v.voltage), part = Math.min(1, v.moment / t), x = X0 + (X1 - X0) * part;
        out.push(line(X0, y, X1, y, GREY, 1, 'stroke-dasharray="3 4"'));
        out.push(text(44, y + 4, String(m), INK, "end"));
        if (part > 0) out.push(line(X0, y, x, y, MASS, 2));
        out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y + '" r="10" ' + ink("fill", MASS) + "/>");
        out.push('<path d="M' + (x - 5).toFixed(1) + " " + y + "h10M" + x.toFixed(1) + " " + (y - 5) + 'v10" stroke="#FFFFFF" stroke-width="2" fill="none"/>');
        // the mark on the time axis stands from the moment of the arrival on
        if (v.moment >= t) out.push(line(at(t), AXIS, at(t), AXIS - 46, MASS, 1.8));
      });
      out.push(text(X0, 172, "0", INK, "middle"), text(X1, 172, "1 m", INK, "middle"));
      out.push(line(X0, AXIS, X1, AXIS, INK, 1.2));
      for (k = 0; k <= END; k += 3) {
        out.push(line(at(k), AXIS, at(k), AXIS + 5, INK, 1.2));
        out.push(text(at(k), AXIS + 19, k === END ? k + " µs" : String(k), INK, "middle"));
      }
      out.push('<path d="M' + at(v.moment).toFixed(1) + " " + (AXIS - 54) + 'l-5 -9h10z" ' + ink("fill", INK) + "/>");
      return out.join("");
    }
  };
})());
