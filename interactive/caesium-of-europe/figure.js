/* P10, chapter 14: caesium-137 in the soil of western Europe from two springs, with decay only; see figure.yaml. Still picture: figs/P10/p10-14-amounts.py. */
chbFigure("caesium-of-europe", (function () {
  var W = 420, H = 270, X0 = 44, X1 = 404, Y0 = 222, Y1 = 40, HALF = 30.08, TESTS = "#475569", FRESH = "#BE185D", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function px(y) { return X0 + (y - 1963) / 97 * (X1 - X0); }
  function py(q) { return Y0 - q / 6 * (Y0 - Y1); }
  function old(y) { return 3.9 * Math.pow(2, -(y + 1 - 1963.5) / HALF); }
  function fresh(y) { return y < 1986 ? 0 : 3.1 * Math.pow(2, -(y + 1 - 1986.3) / HALF); }
  var FIRST = old(1986) + fresh(1986);

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = old(v.year), b = fresh(v.year);
      return { old: a, fresh: b, share: 100 * b / (a + b), say: v.year < 1986 ? "one" : a + b < 0.5 * FIRST ? "half" : "two" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, low = "", top = "", back = "", x = px(v.year);
      for (k = 0; k <= 6; k += 1) out.push(line(X0 - 4, py(k), X0, py(k), 'class="axis"'), text("num", X0 - 8, py(k) + 4, String(k), "end"));
      for (k = 1970; k <= 2050; k += 20) out.push(line(px(k), Y0, px(k), Y0 + 4, 'class="axis"'), text("num", px(k), Y0 + 17, String(k)));
      for (y = 1963; y <= 2060; y += 1) low += (y > 1963 ? "L" : "M") + px(y).toFixed(1) + " " + py(old(y)).toFixed(1);
      for (y = 1986; y <= 2060; y += 1) top += (y > 1986 ? "L" : "M") + px(y).toFixed(1) + " " + py(old(y) + fresh(y)).toFixed(1);
      for (y = 2060; y >= 1986; y -= 1) back += "L" + px(y).toFixed(1) + " " + py(old(y)).toFixed(1);
      out.push('<path stroke="none" fill-opacity="0.25" ' + ink("fill", TESTS) + ' d="' + low + "L" + X1 + " " + Y0 + "L" + X0 + " " + Y0 + 'Z"/>');
      out.push('<path stroke="none" fill-opacity="0.25" ' + ink("fill", FRESH) + ' d="' + top + back + 'Z"/>');
      out.push('<path fill="none" stroke-width="2" ' + ink("stroke", TESTS) + ' d="' + low + '"/>', '<path fill="none" stroke-width="2" ' + ink("stroke", FRESH) + ' d="' + top + '"/>');
      out.push(line(X0, Y0, X0, Y1 - 8, 'class="axis"'), line(X0, Y0, X1, Y0, 'class="axis"'));
      out.push(line(x, Y0, x, py(m.old), 'stroke-width="5" ' + ink("stroke", TESTS)));
      if (m.fresh > 0) out.push(line(x, py(m.old), x, py(m.old + m.fresh), 'stroke-width="5" ' + ink("stroke", FRESH)));
      out.push(text("lab", 8, 14, vi ? "xesi-137 trong đất, PBq" : "caesium-137 in the soil, PBq", "start"), text("lab", (X0 + X1) / 2, 260, vi ? "năm" : "year"));
      out.push('<text class="lab" x="' + X1 + '" y="44" text-anchor="end" ' + ink("fill", FRESH) + ">" + (vi ? "từ tháng 4 năm 1986" : "from April 1986") + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="62" text-anchor="end" ' + ink("fill", TESTS) + ">" + (vi ? "từ các vụ thử" : "from the tests") + "</text>");
      return out.join("");
    },
  };
})());
