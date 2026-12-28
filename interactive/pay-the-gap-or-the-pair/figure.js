/* I2, chapter 6: two ways to fill five places, each with its cost. See figure.yaml. */
chbFigure("pay-the-gap-or-the-pair", (function () {
  var W = 480, H = 330, LOW = 250, K = 9.5, B = 27;                                 // the line of the lower shelf, pixels for one coin, width of a place
  var AIMS = "#7C3AED", BETWEEN = "#0F766E", GOOD = "#15803D";
  // electrons in the three low and the two high places, for 4 to 7 electrons
  var SPREAD = [[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [2, 1, 1, 1, 1], [2, 2, 1, 1, 1]], TOGETHER = [[2, 1, 1, 0, 0], [2, 2, 1, 0, 0], [2, 2, 2, 0, 0], [2, 2, 2, 1, 0]];
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function bill(row, v) {
    var up = row[3] + row[4], pairs = row.filter(function (k) { return k === 2; }).length;
    return { up: up, pairs: pairs, cost: up * v.gap + pairs * v.pair };
  }
  function arrow(x, y, up) {
    var a = up ? y - 9 : y + 9, s = up ? 4 : -4;
    return '<path d="M' + x + " " + (up ? y + 8 : y - 8) + "V" + a + "M" + (x - 3) + " " + (a + s) + "L" + x + " " + a + "L" + (x + 3) + " " + (a + s) + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1.5"/>';
  }
  function shelf(x, y, row, hue) {                                                  // y is the line under the boxes
    return row.map(function (k, i) {
      var a = x - row.length * B / 2 + i * B, m = a + B / 2;
      return '<rect x="' + a + '" y="' + (y - B) + '" width="' + B + '" height="' + B + '" style="fill:none;stroke:' + hue + ';stroke-width:2"/>' +
        (k > 0 ? arrow(k > 1 ? m - 5 : m, y - B / 2, true) : "") + (k > 1 ? arrow(m + 5, y - B / 2, false) : "");
    }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = bill(SPREAD[v.n - 4], v).cost, b = bill(TOGETHER[v.n - 4], v).cost;
      return { spread: a, together: b, say: a < b ? "high" : a > b ? "low" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], high = LOW - B - 6 - K * v.gap;
      [[122, SPREAD, vi ? "toả ra" : "spread out", m.say === "high"], [352, TOGETHER, vi ? "ở chung bên dưới" : "together below", m.say === "low"]].forEach(function (c) {
        var row = c[1][v.n - 4], b = bill(row, v), x = c[0];
        out.push('<rect x="' + (x - 108) + '" y="8" width="216" height="' + (H - 16) + '" rx="8" style="fill:none;stroke:' + (c[3] ? GOOD : "#CBD0D8") + ";stroke-width:" + (c[3] ? 3 : 1.2) + '"/>');
        out.push(shelf(x, LOW, row.slice(0, 3), BETWEEN), shelf(x, high, row.slice(3), AIMS));
        out.push('<path d="M' + (x + 58) + " " + (LOW - B) + "V" + high + '" style="stroke:#8A94A3;stroke-width:1.4;stroke-dasharray:4 3"/>', word(x + 64, (LOW - B + high) / 2 + 5, String(v.gap), "start", lit(AIMS)));
        out.push(word(x, LOW + 22, c[2], "middle"), word(x, LOW + 46, b.up + " × " + v.gap + " + " + b.pairs + " × " + v.pair + " = " + b.cost + (c[3] ? "  ✓" : ""), "middle", c[3] ? "font-weight:700;" + lit(GOOD) : ""));
      });
      return out.join("");
    },
  };
})());
