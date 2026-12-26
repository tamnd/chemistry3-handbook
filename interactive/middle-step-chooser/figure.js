/* O3, chapter 3: two levels that nobody can measure, and the two parts of the hill that they make; see figure.yaml. */
chbFigure("middle-step-chooser", (function () {
  var W = 440, H = 240, HILL = 12.5, BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", MINUS = "\u2212";
  function Y(e) { return 206 - 2.2 * e; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var push = v.top - v.gap, loan = v.gap - (v.top - HILL);
      return { push: push, loan: loan, sum: push + loan, say: loan <= 0 ? "push" : push < 0 ? "loan" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], late = [];
      function text(cls, x, y, s, anchor, colour) {
        late.push('<text class="' + cls + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>");
      }
      function signed(x) { return (x < 0 ? MINUS : "+") + t.num(Math.abs(x), 1); }
      function arrow(x, y1, y2, colour) {
        if (Math.abs(y2 - y1) < 7) return;
        var s = y2 > y1 ? 1 : -1;
        out.push('<line x1="' + x + '" x2="' + x + '" y1="' + t.f2(y1) + '" y2="' + t.f2(y2 - 6 * s) + '" stroke="' + colour + '" stroke-width="1.6"/>' +
          '<path d="M' + (x - 4) + " " + t.f2(y2 - 7 * s) + "L" + (x + 4) + " " + t.f2(y2 - 7 * s) + "L" + x + " " + t.f2(y2) + 'Z" fill="' + colour + '"/>');
      }
      text("num", 14, 16, vi ? "năng lượng, kJ/mol (mô hình)" : "energy, kJ/mol (a model)", "start");
      [[24, 0, v.gap, vi ? "dạng xen kẽ" : "gap form"], [156, HILL, v.top, vi ? "dạng che khuất" : "on top"]].forEach(function (c) {
        out.push('<line class="line" style="stroke-width:3.4" x1="' + c[0] + '" x2="' + (c[0] + 74) + '" y1="' + t.f2(Y(c[1])) + '" y2="' + t.f2(Y(c[1])) + '"/>');
        out.push('<line x1="' + c[0] + '" x2="' + (c[0] + 74) + '" y1="' + t.f2(Y(c[2])) + '" y2="' + t.f2(Y(c[2])) + '" stroke="' + ORANGE + '" stroke-width="2.2" stroke-dasharray="7 5"/>');
        arrow(c[0] + 37, Y(c[2]) + 2, Y(c[1]) - 2, GREY);
        text("num", c[0] + 80, Y(c[1]) + 3.5, t.num(c[1], c[1] ? 1 : 0), "start");
        if (Y(c[1]) - Y(c[2]) > 9) text("num", c[0] + 80, Y(c[2]) + 3.5, String(c[2]), "start", ORANGE);
        text("lab", c[0] + 37, 230, c[3], "middle");
      });
      // the two parts and their sum as bars about one zero line
      var x0 = 340, k = 0.95;
      [[vi ? "phần đẩy" : "push", m.push, BLUE], [vi ? "cho mượn bị mất" : "lost loan", m.loan, ORANGE], [vi ? "tổng" : "sum", m.sum, GREY]].forEach(function (b, i) {
        var y = 62 + 54 * i, w = k * b[1];
        text("lab", x0, y - 7, b[0], "middle", b[2]);
        out.push('<line class="axis" x1="' + x0 + '" x2="' + x0 + '" y1="' + (y - 3) + '" y2="' + (y + 16) + '"/>');
        out.push('<rect x="' + t.f2(Math.min(x0, x0 + w)) + '" y="' + y + '" width="' + t.f2(Math.abs(w)) + '" height="13" fill="' + b[2] + '" fill-opacity="0.75"/>');
        text("num", x0, y + 28, signed(b[1]), "middle");
      });
      return out.join("") + late.join("");
    },
  };
})());
