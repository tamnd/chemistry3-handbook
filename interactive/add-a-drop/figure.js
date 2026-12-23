/* S2, chapter 9: a hill of water in a circle on baking paper, seen a little from above. The widths and heights (in millimetres)
   are those of figs/S2/_s2_09.py. 22 units for a millimetre. */
chbFigure("add-a-drop", (function () {
  var MM = 22, X = 269, Y = 176, DEEP = 0.34, LINE = 15;
  var WIDE = [0, 5.8, 7.6, 8.9, 10.0, 11.0, 11.8, 12.6, 13.4, 14.0, 14.7, 15.3, 15.9];
  var HIGH = [0, 2.7, 3.2, 3.4, 3.6, 3.8, 3.9, 4.0, 4.0, 4.1, 4.1, 4.2, 4.2];

  function hill(n) {                                         // the top from left to right, and then the front of the foot
    var w = WIDE[n] * MM, h = HIGH[n] * MM, p = 2 + 0.9 * Math.max(0, 1 - 2.4 * h / w), d = "", k, t;
    for (k = 0; k <= 40; k += 1) {
      t = Math.PI * k / 40;
      d += (k ? "L" : "M") + (X - w / 2 * Math.cos(t)).toFixed(1) + " " + (Y - h * Math.pow(Math.sin(t), 2 / p)).toFixed(1);
    }
    for (k = 1; k < 24; k += 1) {
      t = Math.PI * k / 24;
      d += "L" + (X + w / 2 * Math.cos(t)).toFixed(1) + " " + (Y + DEEP * w / 2 * Math.sin(t)).toFixed(1);
    }
    var shine = "M" + (X - 0.33 * w).toFixed(1) + " " + (Y - 0.52 * h).toFixed(1) + "Q" + (X - 0.27 * w).toFixed(1) + " " + (Y - 0.8 * h).toFixed(1) + " " +
      (X - 0.12 * w).toFixed(1) + " " + (Y - 0.86 * h).toFixed(1);
    return '<path d="' + d + 'Z" fill="#A9DBF2" stroke="#4A9CC7" stroke-width="3"/><path d="' + shine + '" fill="none" stroke="#FFFFFF" stroke-width="6"/>';
  }

  return {
    view: "0 0 538 260",
    model: function (v) {
      var n = Math.round(v.drops);
      return { count: n, say: n < 4 ? "small" : n < 9 ? "wider" : n < 11 ? "near" : "over" };
    },
    draw: function (v) {
      var n = Math.round(v.drops), r = LINE * MM / 2, s, x = X + 0.3 * r, y = Y + 0.88 * DEEP * r;
      s = '<rect x="2" y="2" width="534" height="256" rx="12" fill="#EAD3A4" stroke="#9A7B45" stroke-width="2"/>';
      s += '<ellipse cx="' + X + '" cy="' + Y + '" rx="' + r + '" ry="' + (DEEP * r).toFixed(1) + '" fill="none" stroke="#4A4F58" stroke-width="4"/>';
      s += hill(n);
      if (n > 10) {                                          // the water that runs over the line in front
        s += '<ellipse cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" rx="36" ry="26" fill="#A9DBF2" stroke="#4A9CC7" stroke-width="3"/>';
        s += '<ellipse cx="' + X + '" cy="' + Y + '" rx="' + (WIDE[n] * MM / 2 - 2).toFixed(1) + '" ry="' + (DEEP * WIDE[n] * MM / 2 - 2).toFixed(1) + '" fill="#A9DBF2"/>';
        // the line, seen through the water
        s += '<path d="M' + (X - r) + " " + Y + "A" + r + " " + (DEEP * r).toFixed(1) + " 0 0 0 " + (X + r) + " " + Y + '" fill="none" stroke="#58788F" stroke-width="3"/>';
      }
      return '<g stroke-linejoin="round" stroke-linecap="round">' + s + "</g>";
    },
  };
})());
