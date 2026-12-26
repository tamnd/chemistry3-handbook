/* F7, chapter 9: two equal bands with a width and a distance that the reader chooses; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("one-broad-band", (function () {
  var W = 440, H = 260, K = 4 * Math.LN2, X0 = 220, UNIT = 14, Y0 = 212, HIGH = 88;

  function text(x, y, words, at) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (at || "middle") + '">' + words + "</text>"; }
  function hill(x, at, w) { return Math.exp(-K * (x - at) * (x - at) / (w * w)); }
  function both(x, v) { return hill(x, -v.gap / 2, v.width) + hill(x, v.gap / 2, v.width); }
  function top(v) {                                             // the place of the right top: three parts, and the lowest one goes, again and again
    var a = 0, b = v.gap / 2, i;
    for (i = 0; i < 120; i++) { var p = a + (b - a) / 3, q = b - (b - a) / 3; if (both(p, v) < both(q, v)) a = p; else b = q; }
    return (a + b) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var limit = v.gap * Math.sqrt(2 * Math.LN2), two = v.width < limit, valley = two ? 100 * (1 - both(0, v) / both(top(v), v)) : 0;
      return { tops: two ? 2 : 1, valley: valley, limit: limit, say: v.gap === 0 ? "same" : !two ? "one" : valley >= 10 ? "two" : "nearly" };
    },
    draw: function (v, m, t) {
      function curve(fn, look) {
        var d = [], x;
        for (x = -14.5; x <= 14.51; x += 0.1) d.push(t.f2(X0 + UNIT * x) + " " + t.f2(Y0 - HIGH * fn(x)));
        return '<path fill="none" d="M' + d.join("L") + '" ' + look + "/>";
      }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', grey = 'stroke="#6B7280" stroke-width="1.2" stroke-dasharray="4 3"', k;
      out += curve(function (x) { return hill(x, -v.gap / 2, v.width); }, grey) + curve(function (x) { return hill(x, v.gap / 2, v.width); }, grey) + curve(function (x) { return both(x, v); }, 'stroke="#9A3412" stroke-width="3"');
      out += '<line x1="14" y1="' + Y0 + '" x2="426" y2="' + Y0 + '" stroke="#6B7280"/>';
      for (k = -12; k <= 12; k += 4) out += '<line x1="' + (X0 + UNIT * k) + '" y1="' + Y0 + '" x2="' + (X0 + UNIT * k) + '" y2="' + (Y0 + 5) + '" stroke="#6B7280"/>' + text(X0 + UNIT * k, Y0 + 20, t.num(k, 0));
      return out + text(X0, 252, t.lang === "vi" ? "cách điểm giữa, cm⁻¹" : "distance from the middle, cm⁻¹");
    },
  };
})());
