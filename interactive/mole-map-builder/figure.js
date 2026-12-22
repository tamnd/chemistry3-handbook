/* P1, chapter 2: the map of mass, amount, molecules and gas volume, with the numbers of a sample that the reader picks.
   The numbers are in figure.yaml. The still twin is figs/P1/p1-02-mole-map-builder.py. */
chbFigure("mole-map-builder", (function () {
  var W = 400, H = 196, MARK = "#0F6868", NA = 6.02214076e23, VM = 24.79;      // the number in a mole; L/mol at 25 degrees and 1 bar
  // the formula, the mass of one mole in g, and 1 when it is a gas at 25 degrees
  var THINGS = [["H\u2082", 2.016, 1], ["N\u2082", 28.014, 1], ["O\u2082", 31.998, 1], ["CO\u2082", 44.009, 1],
    ["NaCl", 58.44, 0], ["C\u2081\u2082H\u2082\u2082O\u2081\u2081", 342.297, 0]];
  var NAME = 'N<tspan dy="3" font-size="8">A</tspan>';
  var X = [50, 200, 350], TW = 46, TH = 21, Y = 62, LOW = 164;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function up(s) { return '<tspan dy="-4" font-size="8">' + s + "</tspan>"; }
  function short(x, t) { return t.num(x, x < 0.1 ? 4 : x < 1 ? 3 : x < 100 ? 2 : 0); }
  function town(x, y, name, value, middle, shut) {
    return '<rect class="' + (shut ? "ref" : "axis") + '" ' + (middle ? 'fill="' + MARK + '" fill-opacity="0.16"' : 'fill="none"') + ' x="' + (x - TW) + '" y="' + (y - TH)
      + '" width="' + 2 * TW + '" height="' + 2 * TH + '" rx="6"/>' + text("lab", x, y - 5, name) + text("lab", x, y + 12, value);
  }
  function road(x1, y1, x2, y2) {                                              // a line with a head at its end
    var d = Math.abs(x2 - x1) + Math.abs(y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 6 * ux, by = y2 - 6 * uy;
    return '<line stroke-width="1.8" ' + ink("stroke", MARK) + ' x1="' + x1 + '" y1="' + y1 + '" x2="' + bx + '" y2="' + by + '"/><path ' + ink("fill", MARK)
      + ' d="M' + x2 + "," + y2 + " L" + (bx - 3.5 * uy) + "," + (by - 3.5 * ux) + " L" + (bx + 3.5 * uy) + "," + (by + 3.5 * ux) + ' Z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = THINGS[v.thing - 1], n = v.m / a[1];
      return { M: a[1], n: n, V: a[2] ? n * VM : 0, say: !a[2] ? "solid" : v.thing === 1 ? "light" : "gas" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", a = THINGS[v.thing - 1], M = t.num(a[1], v.thing === 5 ? 2 : 3), N = m.n * NA;
      var e = Math.floor(Math.log(N) / Math.LN10 + 1e-12), l = X[0] + TW + 4, r = X[1] - TW - 4, i;
      if (t.num(N / Math.pow(10, e), 2) === t.num(10, 2)) e += 1;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", X[1], 22, a[0]));
      out.push(town(X[0], Y, vi ? "khối lượng" : "mass", t.num(v.m, 0) + " g"));
      out.push(town(X[1], Y, vi ? "lượng chất" : "amount", short(m.n, t) + " mol", true));
      out.push(town(X[2], Y, v.thing === 5 ? (vi ? "số NaCl" : "NaCl units") : vi ? "số phân tử" : "molecules", t.num(N / Math.pow(10, e), 2) + " \u00d7 10" + up(e)));
      for (i = 0; i < 2; i++) {
        out.push(road(l + 150 * i, Y - 6, r + 150 * i, Y - 6));
        out.push(road(r + 150 * i, Y + 6, l + 150 * i, Y + 6));
      }
      out.push(text("lab", 125, Y - 14, "\u00f7 " + M) + text("lab", 125, Y + 22, "\u00d7 " + M));
      out.push(text("lab", 275, Y - 14, "\u00d7 " + NAME) + text("lab", 275, Y + 22, "\u00f7 " + NAME));
      if (a[2]) {
        out.push(road(X[1] - 6, Y + TH + 4, X[1] - 6, LOW - TH - 4) + road(X[1] + 6, LOW - TH - 4, X[1] + 6, Y + TH + 4));
        out.push(text("lab", X[1] - 14, 117, "\u00d7 " + t.num(VM, 2), "end") + text("lab", X[1] + 14, 117, "\u00f7 " + t.num(VM, 2), "start"));
      }
      out.push(town(X[1], LOW, vi ? "thể tích khí" : "gas volume", a[2] ? short(m.V, t) + " L" : vi ? "không phải khí" : "not a gas", false, !a[2]));
      return out.join("");
    },
  };
})());
