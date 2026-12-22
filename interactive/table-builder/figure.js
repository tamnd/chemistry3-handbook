/* P1, chapter 7: the table that a rule of filling makes. See figure.yaml. */
chbFigure("table-builder", (function () {
  var W = 400, H = 250;
  var FILL = ["#1D4ED8", "#B45309", "#0D9488", "#86198F", "#5B6470", "#BE123C", "#334155"], LETTER = "spdfghi";

  function subshells(rule) {                           // [n, l], in the order in which they fill
    var out = [], n, l;
    for (n = 1; n <= 12; n++) for (l = 0; l < n && l < 7; l++) out.push([n, l]);
    return out.sort(function (a, b) {
      return rule ? a[0] - b[0] || a[1] - b[1] : a[0] + a[1] - b[0] - b[1] || a[0] - b[0];
    });
  }
  function table(v) {                                  // a new row begins with each s subshell
    var rows = [], left = v.count;
    subshells(v.rule).some(function (s) {
      var n = Math.min(left, v.held * (2 * s[1] + 1));
      if (n <= 0) return true;
      if (s[1] === 0) rows.push([]);
      rows[rows.length - 1].push([s[1], n]);
      left -= n;
      return false;
    });
    return rows;
  }
  function size(row) { return row.reduce(function (s, b) { return s + b[1]; }, 0); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var rows = table(v), high = 0;
      rows.forEach(function (r) { r.forEach(function (b) { high = Math.max(high, b[0]); }); });
      return {
        table: rows, high: high, rows: rows.length, last: size(rows[rows.length - 1]), rule: v.rule, held: v.held,
        say: v.rule ? (v.held === 2 ? "wide" : "both") : ["one", "ours", "three"][v.held - 1]
      };
    },
    draw: function (v, m) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], wide, u, h, l, x;
      wide = m.rule ? Math.max.apply(null, m.table.map(size)) : m.held * (m.high + 1) * (m.high + 1);
      u = Math.min(18, 340 / wide);
      h = Math.min(20, 190 / m.rows);
      m.table.forEach(function (row, p) {
        var at = 0, y = 34 + p * h * 1.04;
        out.push(text("num", 20, y + h * 0.5 + 4, p + 1, "end"));
        row.forEach(function (b) {
          var k, x0 = m.rule || b[0] === 0 ? at : wide - m.held * ((b[0] + 1) * (b[0] + 1) - 1);
          for (k = 0; k < b[1]; k++) {
            out.push('<rect x="' + (28 + u * (x0 + k)).toFixed(2) + '" y="' + y.toFixed(2) + '" width="' + u.toFixed(2) + '" height="' + (h * 0.92).toFixed(2) +
              '" fill="' + FILL[b[0]] + '" fill-opacity="0.25" stroke="' + FILL[b[0]] + '" stroke-width="0.7"/>');
          }
          at = x0 + b[1];
        });
        out.push(text("num", 34 + u * at, y + h * 0.5 + 4, size(row), "start"));
      });
      for (l = 0; l <= m.high; l++) {
        x = 30 + 26 * l;
        out.push('<rect x="' + x + '" y="8" width="10" height="10" fill="' + FILL[l] + '" fill-opacity="0.25" stroke="' + FILL[l] + '" stroke-width="0.7"/>');
        out.push(text("num", x + 14, 17, LETTER[l], "start"));
      }
      return out.join("");
    },
  };
})());
