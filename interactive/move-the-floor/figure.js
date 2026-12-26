/* P6, chapter 7: two forms X and Y of one molecule, each with a ladder of equal steps. The reader lifts the floor of Y, chooses
   its steps and the temperature; see figure.yaml. The colours are those of figs/P6/_p6.py. */
chbFigure("move-the-floor", (function () {
  var W = 440, H = 270, R = 8.314462618e-3, STEP = 4, FOOT = 222, UP = 10.5, TOP = 17, WIDE = 128;
  var WAY = "#1D4ED8", MANY = "#B45309", ENERGY = "#BE123C", GREY = "#6B7280";
  function sum(step, kt) { return 1 / (1 - Math.exp(-step / kt)); }
  function line(x1, y1, x2, y2, color, width) {
    return '<line x1="' + x1 + '" y1="' + y1.toFixed(1) + '" x2="' + x2 + '" y2="' + y2.toFixed(1) + '" stroke="' + color + '" stroke-width="' + width + '"/>';
  }
  function text(c, x, y, s, anchor, color) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + color + '"' : "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var kt = R * v.T, number = sum(v.step, kt) / sum(STEP, kt), price = Math.exp(-v.floor / kt), k = number * price;
      return { share: 100 * k / (1 + k), number: number, price: price, say: k < 1 ? "x" : "y" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], kt = R * v.T, i, j, e, w, y, high, x, color, step, sets = [[70, WAY, 0, STEP], [270, MANY, v.floor, v.step]];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 2; i++) {
        x = sets[i][0];
        color = sets[i][1];
        step = sets[i][3];
        for (j = 0; (e = sets[i][2] + j * step) <= TOP; j++) {
          y = FOOT - UP * e;
          w = WIDE * Math.exp(-e / kt);
          out.push(line(x, y, x + WIDE, y, GREY, 0.6));
          if (w > 0.4) {
            high = Math.min(9, 0.72 * UP * step);
            out.push('<rect x="' + x + '" y="' + (y - high).toFixed(1) + '" width="' + t.f2(w) + '" height="' + high.toFixed(1) + '" fill="' + color + '" fill-opacity="0.6" stroke="' + color + '" stroke-width="0.7"/>');
          }
        }
        out.push(text("lab", x + WIDE / 2, FOOT + 18, i ? "Y" : "X", "middle", color));
        out.push(text("num", x + WIDE / 2, FOOT + 36, (i ? m.share : 100 - m.share).toFixed(0) + " %", "middle", color));
      }
      if (v.floor > 0) {
        y = FOOT - UP * v.floor;
        out.push(line(234, FOOT, 234, y, ENERGY, 2.2));
        out.push('<path d="M229 ' + (y + 7).toFixed(1) + "L234 " + y.toFixed(1) + "L239 " + (y + 7).toFixed(1) + '" fill="none" stroke="' + ENERGY + '" stroke-width="2.2"/>');
      }
      out.push(text("num", 234, FOOT + 14, vi ? "sàn" : "floor", "middle", ENERGY));
      out.push(text("lab", 16, 22, vi ? "năng lượng" : "energy", "start", GREY));
      out.push(text("lab", W - 16, 22, "T = " + v.T + " K", "end", ENERGY));
      return out.join("");
    }
  };
})());
