/* F3, chapter 7: two means with bars of ± u and ± 2u. The bars part at 2u and at 4u, and the difference is clear from 2.83u on. */
chbFigure("bars-overlap", (function () {
  var W = 400, H = 262, ONE = "#4C7391", TWO = "#8A5A00", GOOD = "#2F6B4F", BAD = "#B3471B", Y0 = 196, STEP = 24, XA = 90, XB = 150;

  function Y(q) { return Y0 - STEP * q; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(x1, y1, x2, y2, colour, width, more) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + width +
      '" style="' + ink("stroke", colour) + '" ' + (more || "") + "/>";
  }
  function text(x, y, s, colour) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="start"' + (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function bar(x, q, colour) {
    return line(x, Y(q - 2), x, Y(q + 2), colour, 1.6) + line(x - 7, Y(q - 2), x + 7, Y(q - 2), colour, 1.6) + line(x - 7, Y(q + 2), x + 7, Y(q + 2), colour, 1.6) +
      line(x, Y(q - 1), x, Y(q + 1), colour, 6) + '<circle r="5.5" cx="' + x + '" cy="' + Y(q).toFixed(1) + '" style="' + ink("fill", colour) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ratio = v.d / Math.SQRT2;
      return { ratio: ratio, say: v.d <= 2 ? "none" : ratio <= 2 ? "apart" : v.d <= 4 ? "overlap" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", clear = m.ratio > 2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function gap(q) { return v.d > q ? (vi ? "tách rời" : "apart") : (vi ? "chồng nhau" : "overlap"); }
      // The band runs from the upper end of the left bar of ± 2u, so that the eye finds the overlap.
      if (v.d < 4) out.push('<rect x="' + (XA - 14) + '" width="' + (XB - XA + 28) + '" y="' + Y(2).toFixed(1) + '" height="' + (STEP * (4 - v.d)).toFixed(1) + '" style="' + ink("fill", TWO) + ';fill-opacity:0.12"/>');
      out.push(bar(XA, 0, ONE), bar(XB, v.d, TWO));
      out.push(line(40, Y(0), XA - 12, Y(0), ONE, 1, 'stroke-dasharray="3 3"'), line(40, Y(v.d), XB - 12, Y(v.d), TWO, 1, 'stroke-dasharray="3 3"'));
      out.push(line(46, Y(0), 46, Y(v.d), GOOD, 1.4), text(4, Y(v.d / 2) + 5, t.num(v.d, 1) + " <tspan font-style=\"italic\">u</tspan>"));
      out.push(text(200, 92, (vi ? "thanh dày, ± u: " : "thick bars, ± u: ") + gap(2)));
      out.push(text(200, 116, (vi ? "thanh mảnh, ± 2u: " : "thin bars, ± 2u: ") + gap(4)));
      out.push(text(200, 152, clear ? (vi ? "khác biệt rõ" : "difference clear") : (vi ? "khác biệt chưa rõ" : "difference not clear"), clear ? GOOD : BAD));
      return out.join("");
    },
  };
})());
