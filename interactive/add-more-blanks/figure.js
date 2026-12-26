/* A3, chapter 3: a hundred detection limits, each from its own set of blanks; see figure.yaml. */
chbFigure("add-more-blanks", (function () {
  var W = 460, H = 270, X0 = 40, X1 = 440, Y0 = 222, Y1 = 34, SETS = 100, MOST = 50, TRUE = 2, SLOPE = 4, ENDLESS = 1.6448536269515, BLUE = "#1D4ED8", ORANGE = "#C2410C", kept = {};
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  /* The factor of Student for 5 percent on one side, from the closed form for whole degrees of freedom, by halving. */
  function student(free) {
    var a = 0, b = 10, m, k, i;
    function inside(x) {
      var angle = Math.atan(x / Math.sqrt(free)), c = Math.cos(angle), sum, term;
      if (free % 2) {
        for (sum = 0, term = c, k = 1; k <= free - 2; k += 2) { sum += term; term *= c * c * (k + 1) / (k + 2); }
        return 2 / Math.PI * (angle + Math.sin(angle) * sum);
      }
      for (sum = 0, term = 1, k = 0; k <= free - 2; k += 2) { sum += term; term *= c * c * (k + 1) / (k + 2); }
      return Math.sin(angle) * sum;
    }
    for (i = 0; i < 60; i += 1) { m = (a + b) / 2; if (inside(m) < 0.9) a = m; else b = m; }
    return (a + b) / 2;
  }
  /* The blanks of a drawing: SETS rows of MOST numbers of a bell, always the same for the same number of the drawing. */
  function blanks(drawing) {
    var x = 1000 * drawing + 7, rows = [], j, i, u;
    function next() { x = 48271 * x % 2147483647; return x / 2147483647; }
    if (kept[drawing]) return kept[drawing];
    for (j = 0; j < SETS; j += 1) for (rows.push([]), i = 0; i < MOST; i += 1) { u = next(); rows[j].push(Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * next())); }
    kept[drawing] = rows;
    return rows;
  }
  function limits(v) {
    var factor = student(v.n - 1);
    return blanks(v.drawing).map(function (row) {
      var some = row.slice(0, v.n), mean = some.reduce(function (a, b) { return a + b; }, 0) / v.n;
      return 2 * factor * TRUE * Math.sqrt(some.reduce(function (a, b) { return a + (b - mean) * (b - mean); }, 0) / (v.n - 1)) / SLOPE;
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = limits(v), low = Math.min.apply(null, all), high = Math.max.apply(null, all);
      return { factor: student(v.n - 1), low: low, high: high, say: high > 3 * low ? "three" : high > 2 * low ? "two" : "near" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', all = limits(v), top = 5, k;
      function py(y) { return Y0 - (Y0 - Y1) * y / top; }
      for (k = 0; k <= top; k += 1) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 6, py(k) + 4, t.num(k, 0), "end");
      out += line("", X0, py(ENDLESS), X1, py(ENDLESS), ' stroke-width="2" stroke-dasharray="6 4" ' + ink("stroke", ORANGE));
      for (k = 0; k < SETS; k += 1) out += '<circle r="3" ' + ink("fill", BLUE) + ' cx="' + t.f2(X0 + (X1 - X0) * (k + 1) / (SETS + 1)) + '" cy="' + t.f2(py(all[k])) + '"/>';
      out += text("num", X0, 18, vi ? "giới hạn phát hiện, µg/L" : "detection limit, µg/L", "start");
      return out + text("num", X0, 244, vi ? "mỗi chấm: một bộ mẫu trắng của riêng nó" : "each dot: one set of blanks", "start") + text("num", X0, 262, vi ? "nét đứt cam: với vô số mẫu trắng" : "orange, broken: with endless blanks", "start");
    },
  };
})());
