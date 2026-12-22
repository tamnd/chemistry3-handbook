/* F2, chapter 11: one tap between two tubes and a flask, in three positions. The way that is open is coloured. No position joins the two tubes. */
chbFigure("tap-with-two-ways", (function () {
  var W = 440, H = 300, GLASS = "#3B78A8", GAS = "#C9D0E6", VAC = "#CBCED1", BLUE = "#3357A8", GREY = "#7A828C", CX = 150, TAP = 158, NAMES = ["", "vacuum", "closed", "gas"];

  function tube(pts, fill) {
    var d = "M" + pts.map(function (p) { return p[0] + " " + p[1]; }).join("L");
    return '<path d="' + d + '" fill="none" stroke="' + GLASS + '" stroke-width="17"/><path d="' + d + '" fill="none" stroke="' + fill + '" stroke-width="12"/>';
  }
  function arrow(x, y0, y1, colour) {
    var s = y1 > y0 ? -1 : 1;
    return '<path d="M' + x + " " + y0 + "V" + (y1 + 8 * s) + '" stroke="' + colour + '" stroke-width="3"/><path d="M' + (x - 6) + " " + (y1 + 10 * s) + "L" + x + " " + y1 + "L" + (x + 6) + " " + (y1 + 10 * s) + 'Z" fill="' + colour + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var state = NAMES[v.tap];
      return { up: state === "vacuum" ? 1 : 0, low: state === "gas" ? 1 : 0, say: state };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", state = m.say, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], colour = state === "gas" ? GAS : VAC;
      out.push(tube([[14, 78], [286, 78]], GAS));
      out.push(tube([[14, 34], [286, 34]], VAC));
      out.push(tube([[CX + 14, TAP - 14], [CX + 32, 112], [CX + 32, 41]], state === "vacuum" ? VAC : "#fff"));
      out.push(tube([[CX - 14, TAP - 14], [CX - 32, 112], [CX - 32, 85]], state === "gas" ? GAS : "#fff"));
      out.push(tube([[CX, TAP + 14], [CX, 212]], state === "closed" ? VAC : colour));
      out.push('<circle cx="' + CX + '" cy="246" r="40" fill="' + colour + '" stroke="' + GLASS + '" stroke-width="3"/>');
      out.push('<path d="M' + (CX - 37) + " 258A40 40 0 0 0 " + (CX + 37) + ' 258Z" fill="#94B79C"/>');
      out.push('<rect x="' + (CX - 13) + '" y="196" width="26" height="16" rx="2" fill="#9FBCD2" stroke="' + GLASS + '" stroke-width="2"/>');
      out.push('<circle cx="' + CX + '" cy="' + TAP + '" r="25" fill="#979FA8" stroke="#1a1a1a" stroke-width="2"/>');
      if (state === "closed") {
        out.push('<path d="M' + (CX - 19) + " " + TAP + "H" + (CX + 19) + '" stroke="#fff" stroke-width="10"/>');
      } else {
        out.push('<path d="M' + (state === "gas" ? CX - 17 : CX + 17) + " " + (TAP - 17) + "L" + CX + " " + (TAP + 1) + "V" + (TAP + 24) + '" fill="none" stroke="' + colour + '" stroke-width="10"/>');
      }
      if (state === "gas") {
        out.push(arrow(CX - 62, 104, 176, BLUE));
      } else if (state === "vacuum") {
        out.push(arrow(CX + 62, 176, 104, GREY));
      }
      out.push('<text class="lab" x="300" y="39">' + (vi ? "chân không" : "vacuum") + "</text>");
      out.push('<text class="lab" x="300" y="83">' + (vi ? "khí trơ" : "inert gas") + "</text>");
      out.push('<text class="lab" x="232" y="163">' + (state === "gas" ? (vi ? "mở về phía khí" : "open to the gas") : state === "vacuum" ? (vi ? "mở về phía bơm" : "open to the pump") : (vi ? "đóng" : "closed")) + "</text>");
      return out.join("");
    },
  };
})());
