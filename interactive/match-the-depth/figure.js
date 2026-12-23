/* A1, chapter 10: match the colour of an unknown with a known solution by its depth; see figure.yaml. */
chbFigure("match-the-depth", (function () {
  var W = 400, H = 200, FLOOR = 178, MM = 3.4, KNOWN = 20, BLUE = [0.0300, 0.0070, 0.0016], SHARES = [1.6, 0.8, 1.25, 2, 0.5, 0.625], SEES = -Math.log(0.95) / Math.LN10;

  function colour(mm) {      // the colour of white light behind mm millimetres of the known solution
    return "rgb(" + BLUE.map(function (a) {
      var x = Math.pow(10, -a * mm);
      return Math.round(255 * (x <= 0.0031308 ? 12.92 * x : 1.055 * Math.pow(x, 1 / 2.4) - 0.055));
    }).join(",") + ")";
  }
  function same(v) { return SHARES[v.unknown - 1] * v.depth; }     // so many millimetres of the known solution look like this
  function tube(x, mm, fill, t) {
    var h = mm * MM;
    return '<rect x="' + (x - 24) + '" y="' + t.f2(FLOOR - h) + '" width="48" height="' + t.f2(h) + '" fill="' + fill + '"/>' +
      '<path class="glass" d="M' + (x - 24) + " 18V" + FLOOR + "H" + (x + 24) + 'V18"/>' +
      '<text class="num" x="' + x + '" y="' + (FLOOR + 14) + '" text-anchor="middle">' + t.num(mm, mm % 1 ? 1 : 0) + " mm</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = BLUE[0] * (same(v) - KNOWN);
      return { ratio: Math.round(100 * KNOWN / v.depth) / 100, say: Math.abs(d) < SEES ? "equal" : d > 0 ? "dark" : "pale" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", x = 290, y = 98, r = 62;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        tube(50, KNOWN, colour(KNOWN), t) + tube(140, v.depth, colour(KNOWN * SHARES[v.unknown - 1]), t) +
        '<text class="num" x="50" y="11" text-anchor="middle">' + (vi ? "đã biết" : "known") + "</text>" +
        '<text class="num" x="140" y="11" text-anchor="middle">' + (vi ? "chưa biết" : "unknown") + "</text>" +
        '<path d="M' + x + " " + (y - r) + "A" + r + " " + r + " 0 0 0 " + x + " " + (y + r) + 'Z" fill="' + colour(KNOWN) + '"/>' +
        '<path d="M' + x + " " + (y - r) + "A" + r + " " + r + " 0 0 1 " + x + " " + (y + r) + 'Z" fill="' + colour(same(v)) + '"/>' +
        '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="none" stroke="#5B6472"/>' +
        '<text class="num" x="' + x + '" y="192" text-anchor="middle">' + (vi ? "mắt nhìn từ trên xuống thấy" : "what the eye sees from above") + "</text>";
    },
  };
})());
