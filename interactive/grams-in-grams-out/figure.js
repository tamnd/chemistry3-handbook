/* S15, chapter 6: from the grams of baking soda to the grams of carbon dioxide, over the moles.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-06-grams-in-grams-out.py. */
chbFigure("grams-in-grams-out", (function () {
  var W = 400, H = 220, MARK = "#0F6868", COUNTS = "#B45309", GREY = "#6B7280", X = [95, 305], GAS = "CO\u2082";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, more) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (more || "") + ">" + s + "</text>"; }
  function arrow(a, b, y) {
    return '<line stroke-width="2" ' + ink("stroke", MARK) + ' x1="' + a + '" y1="' + y + '" x2="' + (b - 6) + '" y2="' + y + '"/><path ' + ink("fill", MARK)
      + ' d="M' + b + "," + y + " L" + (b - 7) + "," + (y - 4) + " L" + (b - 7) + "," + (y + 4) + ' Z"/>';
  }
  function town(x, y, a, b, strong) {
    return '<rect class="axis" ' + (strong ? 'fill="' + MARK + '" fill-opacity="0.18" stroke-width="2"' : 'fill="none"') + ' x="' + (x - 62) + '" y="' + (y - 21) + '" width="124" height="42" rx="6"/>'
      + text("lab", x, y - 4, a) + text("lab", x, y + 14, b);
  }
  function up(x, a, b) {                 // an arrow from the height a to the height b
    var s = b < a ? 1 : -1;
    return '<line stroke-width="2" ' + ink("stroke", MARK) + ' x1="' + x + '" y1="' + a + '" x2="' + x + '" y2="' + (b + 6 * s) + '"/><path ' + ink("fill", MARK)
      + ' d="M' + x + "," + b + " L" + (x - 4) + "," + (b + 7 * s) + " L" + (x + 4) + "," + (b + 7 * s) + ' Z"/>';
  }
  function bar(x, g, hex) { return '<rect x="' + (x - 62) + '" y="12" width="' + (12.4 * g).toFixed(2) + '" height="12" ' + ink("fill", hex) + ' fill-opacity="0.65"/>'; }
  function three(x) { return x >= 0.0995 ? 3 : 4; }                   // three digits

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.m / 84.01;
      return { n: n, g: n * 44.01, say: v.m < 3 ? "little" : v.m <= 5 ? "cup" : "much" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", soda = vi ? "muối nở" : "baking soda", n = t.num(m.n, three(m.n)) + " mol";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(bar(X[0], v.m, GREY) + bar(X[1], m.g, COUNTS));
      out.push(town(X[0], 54, soda, t.num(v.m, 1) + " g") + town(X[1], 54, GAS, t.num(m.g, m.g < 1 ? 2 : 1) + " g"));
      out.push(town(X[0], 170, soda, n, 1) + town(X[1], 170, GAS, n, 1));
      out.push(up(X[0], 80, 144) + up(X[1], 144, 80) + arrow(162, 238, 170));
      out.push(text("lab", X[0] + 38, 116, "\u00f7 " + t.num(84.01, 2)) + text("lab", X[1] + 38, 116, "\u00d7 " + t.num(44.01, 2)));
      out.push(text("lab", 200, 160, vi ? "1 : 1" : "1 for 1") + text("lab", 200, 212, vi ? "đi qua số mol" : "across at the moles"));
      return out.join("");
    },
  };
})());
