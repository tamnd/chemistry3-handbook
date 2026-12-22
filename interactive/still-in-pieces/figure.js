/* F2, chapter 8: the still goes up from below. The places are centimetres of the still picture, with the lowest point of the flask at (0, 0). */
chbFigure("still-in-pieces", (function () {
  var W = 440, H = 330, K = 9.4, X0 = 122, Y0 = 226, BENCH = -10.4, DEEP = 3.1, INK = "#1a1a1a", STEEL = "#6F7B86", PALE = "#D5DADF", GLASS = "#F1F6FA", BLUE = "#8FB0DA", LINE = "#1F5FB4", RED = "#B3472F";
  var FLASK = "M1 10.69V7.69C1.8 7.4 3.91 6.2 3.91 3.84A3.91 3.84 0 0 0 -3.91 3.84C-3.91 6.2 -1.8 7.4 -1 7.69V10.69";

  function X(x) { return (X0 + K * x).toFixed(2); }
  function Y(y) { return (Y0 - K * y).toFixed(2); }
  function poly(p, how) { return '<path d="M' + p.map(function (q) { return X(q[0]) + " " + Y(q[1]); }).join("L") + 'Z" ' + how + "/>"; }
  function line(a, b, how) { return '<path d="M' + X(a[0]) + " " + Y(a[1]) + "L" + X(b[0]) + " " + Y(b[1]) + '" fill="none" ' + how + "/>"; }
  function box(x0, y0, x1, y1, how) { return poly([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], how); }
  function arrow(a, b, col) {
    var dx = b[0] - a[0], dy = b[1] - a[1], n = Math.sqrt(dx * dx + dy * dy);
    dx /= n; dy /= n;
    return line(a, [b[0] - 0.8 * dx, b[1] - 0.8 * dy], 'stroke="' + col + '" stroke-width="2.2"') + poly([b, [b[0] - 1.1 * dx - 0.55 * dy, b[1] - 1.1 * dy + 0.55 * dx], [b[0] - 1.1 * dx + 0.55 * dy, b[1] - 1.1 * dy - 0.55 * dx]], 'fill="' + col + '"');
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gap = v.step > 1 ? Math.max(0, v.down - DEEP) : 0;
      return { gap: gap, say: v.step === 1 || v.down === 0 ? "s" + v.step : gap > 0 ? "free" : "touch" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = v.step, d = v.down, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], thin = 'stroke="' + INK + '" stroke-width="1.4"', top = -2.8 - d, k;
      out.push(line([-12.5, BENCH], [33, BENCH], 'class="ground"'));
      /* the first stand and its clamp */
      out.push(box(-11, BENCH, -6, BENCH + 0.6, 'fill="' + PALE + '" ' + thin) + line([-8.6, BENCH + 0.6], [-8.6, 15], 'stroke="' + STEEL + '" stroke-width="4"') + line([-8.6, 9.4], [-1, 9.4], 'stroke="' + STEEL + '" stroke-width="3"'));
      if (s > 1) {
        /* the table, the hot plate, the bath */
        out.push(line([-3.6, BENCH + 0.4], [3.6, top - 0.4], 'stroke="' + STEEL + '" stroke-width="3"') + line([3.6, BENCH + 0.4], [-3.6, top - 0.4], 'stroke="' + STEEL + '" stroke-width="3"'));
        out.push(box(-4.6, BENCH, 4.6, BENCH + 0.45, 'fill="' + PALE + '" ' + thin) + box(-4.6, top - 0.45, 4.6, top, 'fill="' + PALE + '" ' + thin));
        out.push(box(-5.5, top, 5.5, top + 1.9, 'fill="' + (s === 6 ? "#E9C3B8" : PALE) + '" ' + thin));
        out.push(box(-6, top + 2, 6, top + 2 + 0.8 + DEEP, 'fill="#DDE1E5"') + line([-6, top + 5.9], [6, top + 5.9], 'stroke="' + STEEL + '"'));
        out.push('<path d="M' + X(-6.2) + " " + Y(top + 7) + "L" + X(-6) + " " + Y(top + 6.7) + "V" + Y(top + 2) + "H" + X(6) + "V" + Y(top + 6.7) + "L" + X(6.2) + " " + Y(top + 7) + '" fill="none" stroke="' + INK + '" stroke-width="1.6"/>');
      }
      /* the flask */
      out.push('<g transform="translate(' + X0 + " " + Y0 + ") scale(" + K + " " + -K + ')"><path d="' + FLASK + 'Z" fill="' + GLASS + '" fill-opacity="0.75"/><path d="M-3.9 3.6A3.91 3.84 0 0 1 3.9 3.6Z" fill="' + BLUE + '"/><path d="' + FLASK + '" fill="none" stroke="' + INK + '" stroke-width="0.19"/></g>');
      if (s > 2) {
        out.push(box(-0.75, 9.8, 0.75, 16.2, 'fill="' + GLASS + '" ' + thin) + poly(s > 3 ? [[0, 14.6], [17.5, 8.9], [17.2, 7.95], [0, 13.6]] : [[0, 14.6], [4.4, 13.17], [4.1, 12.25], [0, 13.6]], 'fill="' + GLASS + '" ' + thin) + box(-0.68, 13.3, 0.68, 14.9, 'fill="' + GLASS + '"'));
        out.push(box(-0.24, 14, 0.24, 22, 'fill="#fff" ' + thin) + line([0, 14], [0, s === 6 ? 19 : 15.6], 'stroke="' + RED + '" stroke-width="2"') + '<circle cx="' + X(0) + '" cy="' + Y(14) + '" r="4" fill="' + RED + '"/>' + box(-0.95, 15.8, 0.95, 16.9, 'fill="' + STEEL + '"'));
      }
      if (s > 3) {
        out.push(box(7.2, BENCH, 12, BENCH + 0.6, 'fill="' + PALE + '" ' + thin) + line([9.6, BENCH + 0.6], [9.6, 15], 'stroke="' + STEEL + '" stroke-width="4"'));
        out.push(poly([[6, 13.6], [6.4, 14.85], [7.06, 14.63], [6.66, 13.4]], 'fill="' + (s === 6 ? BLUE : GLASS) + '" ' + thin) + poly([[13.5, 8.23], [13.1, 6.99], [12.43, 7.21], [12.83, 8.44]], 'fill="' + (s === 6 ? BLUE : GLASS) + '" ' + thin));
        out.push(poly([[5.19, 13.87], [15.17, 10.63], [14.31, 7.96], [4.32, 11.21]], 'fill="' + (s === 6 ? "#C9D9EE" : GLASS) + '" ' + thin) + poly([[0.8, 14.33], [17.5, 8.9], [17.2, 7.95], [0.8, 13.35]], 'fill="#fff" ' + thin));
        out.push('<path d="M' + X(17.3) + " " + Y(8.95) + "Q" + X(17.95) + " " + Y(8.9) + " " + X(17.95) + " " + Y(8.2) + "V" + Y(5.4) + "H" + X(16.95) + "V" + Y(8) + 'Z" fill="#fff" ' + thin + "/>");
        out.push(poly([[9.7, 13.1], [10.6, 12.8], [9.5, 9.35], [8.6, 9.65]], 'fill="' + STEEL + '"'));
      }
      if (s > 4) {
        out.push(box(14.4, BENCH, 20.4, -1.2, 'fill="#DCCFB4" stroke="#8A6A2F" stroke-width="1.2"'));
        if (s === 6) out.push(poly([[14.65, -1.2], [20.15, -1.2], [20.4, -0.9], [20.3, 0], [14.5, 0], [14.4, -0.9]], 'fill="#DCE8F5"') + '<circle cx="' + X(17.45) + '" cy="' + Y(4.2) + '" r="2.8" fill="' + LINE + '"/>');
        out.push('<path d="M' + X(15.9) + " " + Y(7.9) + "L" + X(16.14) + " " + Y(7.7) + "V" + Y(5.4) + "L" + X(14.4) + " " + Y(-0.6) + "V" + Y(-1.2) + "H" + X(20.4) + "V" + Y(-0.6) + "L" + X(18.66) + " " + Y(5.4) + "V" + Y(7.7) + "L" + X(18.9) + " " + Y(7.9) + '" fill="none" stroke="' + INK + '" stroke-width="1.6" stroke-linejoin="round"/>');
      }
      out.push(box(-1.4, 9, 1.4, 9.8, 'fill="' + STEEL + '"'));
      if (s === 6) {
        out.push(arrow([12.2, 3.2], [12.7, 6.8], LINE) + arrow([6.8, 15], [7.4, 18.6], LINE));
        if (d === 0) for (k = -1; k < 2; k++) out.push(arrow([3 * k, top + 0.4], [3 * k, top + 2.6], RED));
        out.push('<text class="lab" x="' + X(12.2) + '" y="' + Y(1.8) + '" text-anchor="middle">' + (vi ? "nước vào" : "water in") + '</text><text class="lab" x="' + X(8.1) + '" y="' + Y(18) + '">' + (vi ? "nước ra" : "water out") + "</text>");
      }
      if (s === 5) out.push(arrow([23.4, 6.6], [18.6, 6.6], RED) + '<text class="lab" x="' + X(23.8) + '" y="' + Y(6.2) + '">' + (vi ? "đầu hở" : "open end") + "</text>");
      if (s === 1) out.push(arrow([-4.6, 12.6], [-1.7, 9.9], RED) + '<text class="lab" x="' + X(-6.6) + '" y="' + Y(13.1) + '">' + (vi ? "kẹp thứ nhất" : "first clamp") + "</text>");
      if (s === 4) out.push(arrow([13.2, 14.8], [10.9, 12.4], RED) + '<text class="lab" x="' + X(13.4) + '" y="' + Y(15) + '">' + (vi ? "kẹp thứ hai" : "second clamp") + "</text>");
      if (s === 2 && d === 0) out.push(arrow([9, -6.5], [9, -1.5], RED));
      if (s > 1 && d > 0) out.push(arrow([9, -2.4], [9, -2.4 - Math.max(1.4, d)], RED));
      return out.join("");
    },
  };
})());
