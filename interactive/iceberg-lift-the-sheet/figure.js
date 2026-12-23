/* S2, chapter 4: the iceberg behind a sheet of paper. The points are BERG of figs/S2/_s2_04.py; one tenth of the area is over the water
   line y = 0. 50 units for one unit of the drawing. The red line stands `guess` steps under the water, and the ice ends at step 5. */
chbFigure("iceberg-lift-the-sheet", (function () {
  var TIP = [[-2.697, 0], [-2.3, 0.214], [-1.3, 0.164], [-0.6, 1.414], [0.15, 1.814], [0.8, 0.764], [1.7, 0.464], [2.319, 0]];
  var LOW = [[2.319, 0], [2.7, -0.286], [3.7, -1.186], [3.95, -2.386], [3.1, -3.686], [1.9, -4.386], [0.9, -5.286], [-0.4, -4.986], [-1.6, -4.786], [-2.9, -3.686], [-3.8, -2.486], [-4.1, -1.286], [-3.6, -0.486], [-2.697, 0]];
  var W = 640, H = 480, SEA = 120, CX = 325, U = 50, STEP = 1.057;

  function path(p) {
    return "M" + p.map(function (q) { return (CX + U * q[0]).toFixed(1) + " " + (SEA - U * q[1]).toFixed(1); }).join("L") + "Z";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.guess), open = Math.round(v.pull);
      return { open: open, say: !open ? "guess" : n < 5 ? "more" : n === 5 ? "right" : "less" };
    },
    draw: function (v) {
      var open = Math.round(v.pull), y = SEA + U * STEP * Math.round(v.guess), k;
      var s = '<rect x="2" y="2" width="636" height="476" rx="12" fill="#E4F3FA"/><rect x="2" y="' + SEA + '" width="636" height="' + (H - SEA - 2) + '" fill="#8CCBE6"/>';
      if (open) s += '<path d="' + path(LOW) + '" fill="#B6DEF0" stroke="#4F9FC4" stroke-width="2.5"/>';
      s += '<path d="' + path(TIP) + '" fill="#FFFFFF" stroke="#4F9FC4" stroke-width="2.5"/>';
      s += '<path d="M2 ' + SEA + 'H638" stroke="#4A9CC7" stroke-width="3" fill="none"/>';
      if (!open) {
        s += '<rect x="18" y="' + SEA + '" width="604" height="346" rx="3" fill="#FFFFFF" stroke="#5B6472" stroke-width="2"/>';
        for (k = 1; k < 14; k += 1) s += '<path d="M19 ' + (SEA + 24.5 * k) + 'H621" stroke="#A9BBD6" stroke-width="1.5"/>';
      }
      return s + '<path d="M40 ' + y.toFixed(1) + 'H600" stroke="#D8392F" stroke-width="6" stroke-linecap="round"/>' +
        '<circle cx="40" cy="' + y.toFixed(1) + '" r="10" fill="#D8392F"/><circle cx="600" cy="' + y.toFixed(1) + '" r="10" fill="#D8392F"/>';
    },
  };
})());
