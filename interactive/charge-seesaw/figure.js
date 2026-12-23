/* S13, chapter 3: a seesaw with one ball for each charge. It leans to the side that has more. */
chbFigure("charge-seesaw", (function () {
  var W = 400, H = 210, SYMBOLS = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca".split(" "), PROTON = "#BE123C", ELECTRON = "#1D4ED8";

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = v.p - v.e;
      return { charge: q, say: q === 0 ? "even" : Math.abs(q) > 3 ? "far" : q > 0 ? "plus" : "minus" };
    },
    draw: function (v, m, t) {
      var lean = -Math.max(-10, Math.min(10, 4 * m.charge)), q = Math.abs(m.charge);     // degrees, plus is clockwise
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', side, n, k, x, y;
      out += '<g transform="rotate(' + lean + ' 200 130)"><line class="line" style="stroke-width:4" x1="38" y1="130" x2="362" y2="130"/>';
      for (side = -1; side <= 1; side += 2) {
        n = side < 0 ? v.p : v.e;
        for (k = 0; k < n; k++) {
          x = 200 + side * (30 + 22 * (k % 6)); y = 118 - 21 * Math.floor(k / 6);
          out += '<circle cx="' + x + '" cy="' + y + '" r="9.5" style="fill:' + (side < 0 ? PROTON : ELECTRON) + '"/><path d="M' + (x - 5) + " " + y + "h10" +
            (side < 0 ? "M" + x + " " + (y - 5) + "v10" : "") + '" style="stroke:#fff;stroke-width:1.8"/>';
        }
      }
      out += '</g><path class="line" d="M200 133L184 162H216Z"/>';
      return out + '<text class="lab" style="font-size:26px" x="200" y="196" text-anchor="middle">' + SYMBOLS[v.p - 1] +
        (q ? '<tspan style="font-size:17px" dy="-10">' + (q > 1 ? q : "") + (m.charge > 0 ? "+" : "−") + "</tspan>" : "") + "</text>";
    }
  };
})());
