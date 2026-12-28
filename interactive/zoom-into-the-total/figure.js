/* Q2, chapter 1: the total energy of a water molecule and its last tenth, six times. The bar of each step is the last tenth of the bar before it.
   See figure.yaml. The still twin is figs/Q2/q2-01-zoom-into-the-total.py. */
chbFigure("zoom-into-the-total", (function () {
  var W = 440, H = 236, X0 = 74, X1 = 400, GREY = "#6B7280", BLUE = "#1D4ED8", GREEN = "#166534", ORANGE = "#B45309";
  var SAY = ["whole", "atoms", "bonds", "one", "gaps", "small"], COLOUR = [GREY, GREY, GREEN, GREEN, ORANGE, ORANGE];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function size(s) { return 200000 / Math.pow(10, s - 1); }
  function spaced(n) { return n < 10000 ? String(n) : String(n).replace(/(\d)(?=(\d{3})+$)/g, "$1 "); }
  function bar(x0, x1, y, h, hex, o) {
    return "<rect " + ink("fill", hex) + ' fill-opacity="' + o + '" x="' + x0.toFixed(1) + '" y="' + y + '" width="' + (x1 - x0).toFixed(1) + '" height="' + h + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { size: size(v.s), part: Math.pow(10, v.s - 1), say: SAY[v.s - 1] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, y, c;
      for (i = 1; i <= v.s; i++) {
        y = 14 + 32 * (i - 1);
        c = COLOUR[i - 1];
        out.push(bar(X0, X1, y, 16, c, i === v.s ? 0.55 : 0.22));
        out.push(text("lab", X0 - 8, y + 12, spaced(size(i)), "end"));
        if (i < 6) out.push(bar(X1 - (X1 - X0) / 10, X1, y, 16, BLUE, i < v.s ? 0.75 : 0.4));
        if (i < v.s) {
          out.push("<path " + ink("stroke", BLUE) + ' fill="none" stroke-dasharray="4 3" d="M' + (X1 - (X1 - X0) / 10).toFixed(1) + " " + (y + 16) + "L" + X0 + " " + (y + 32) + "M" + X1 + " " + (y + 16) + "L" + X1 + " " + (y + 32) + '"/>');
        }
      }
      y = 14 + 32 * (v.s - 1);
      if (v.s === 3) {
        out.push(bar(X1 - (X1 - X0) * 927 / 2000, X1, y + 21, 5, GREEN, 1));
        out.push(text("lab", X1, y + 42, vi ? "hai liên kết của nước, 927 kJ/mol" : "the two bonds of water, 927 kJ/mol", "end"));
      }
      if (v.s === 5) {
        out.push(bar(X1 - (X1 - X0) * 8 / 20, X1, y + 21, 5, ORANGE, 1));
        out.push(text("lab", X1, y + 42, vi ? "dải ±4 kJ/mol" : "a band of ±4 kJ/mol", "end"));
      }
      if (v.s === 6) {
        out.push(bar(X1 - (X1 - X0) / 4, X1, y + 21, 5, ORANGE, 1));
        out.push(text("lab", X1, y + 42, vi ? "hai dạng của ethanol, 0,5 kJ/mol" : "two shapes of ethanol, 0.5 kJ/mol", "end"));
      }
      return out.join("");
    },
  };
})());
