/* P8, chapter 8: n molecules or none, the share of the soap in balls; see figure.yaml. */
chbFigure("mcl-sixty-or-none", (function () {
  var W = 460, H = 290, X0 = 44, X1 = 330, Y0 = 246, Y1 = 44, BALL = "#BE123C", FREE = "#1864AB", C0 = 8;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  /* Single molecules x at a total: x + C0 (x / C0)^n = total, found by halving. */
  function free(total, n) {
    var a = 0, b = total, k, x;
    for (k = 0; k < 60; k++) { x = (a + b) / 2; if (x + C0 * Math.pow(x / C0, n) > total) b = x; else a = x; }
    return (a + b) / 2;
  }
  function X(c) { return X0 + (X1 - X0) * c / 40; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 100; }
  function curve(n, look) {
    var path = [], c;
    for (c = 0.25; c <= 40; c += 0.25) path.push(X(c).toFixed(1) + " " + Y(100 * (1 - free(c, n) / c)).toFixed(1));
    return '<path d="M' + path.join(" L") + '" fill="none" ' + look + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var f = free(v.total, v.size), s = 100 * (1 - f / v.total); return { single: f, share: s, say: s < 5 ? "none" : v.total >= 16 ? "all" : "some" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', top, cut, B0 = 368, B1 = 412;
      function U(c) { return Y0 - (Y0 - Y1) * c / 40; }
      out += text(8, 20, vi ? "trong quả cầu, %" : "in balls, %", "start") + text(B1 + 40, 20, vi ? "xà phòng, mmol/L" : "soap, mmol/L", "end");
      [0, 25, 50, 75, 100].forEach(function (p) { out += line(X0, Y(p), X1, Y(p), "stroke-opacity:" + (p ? 0.2 : 1)) + text(X0 - 6, Y(p) + 4, String(p), "end"); });
      out += line(X0, Y1, X0, Y0);
      [0, 8, 16, 24, 32, 40].forEach(function (c) { out += line(X(c), Y0, X(c), Y0 + 4) + text(X(c), Y0 + 17, String(c)); });
      out += curve(60, 'stroke="#868E96" stroke-width="1.2" stroke-dasharray="4 3"') + curve(v.size, 'stroke="' + BALL + '" stroke-width="2.4"');
      out += line(X(v.total), Y0, X(v.total), Y(m.share), "stroke-dasharray:3 3;stroke-opacity:0.6");
      out += '<circle cx="' + X(v.total).toFixed(1) + '" cy="' + Y(m.share).toFixed(1) + '" r="5" fill="' + BALL + '"/>';
      /* The column at the right: single ones below, those in balls above. */
      top = U(v.total); cut = U(m.single);
      out += line(B0 - 8, Y0, B1 + 8, Y0);
      out += '<rect x="' + B0 + '" y="' + cut.toFixed(1) + '" width="' + (B1 - B0) + '" height="' + (Y0 - cut).toFixed(1) + '" fill="' + FREE + '" fill-opacity="0.55"/>';
      out += '<rect x="' + B0 + '" y="' + top.toFixed(1) + '" width="' + (B1 - B0) + '" height="' + (cut - top).toFixed(1) + '" fill="' + BALL + '" fill-opacity="0.55"/>';
      out += line(B0 - 8, U(8), B1 + 8, U(8), "stroke-dasharray:4 3") + text(B1 + 14, U(8) + 4, "8", "start");
      out += text((B0 + B1) / 2, Y0 + 17, vi ? "đơn lẻ" : "single", "middle", FREE) + text((B0 + B1) / 2, 36, vi ? "trong quả cầu" : "in balls", "middle", BALL);
      return out + text((X0 + X1) / 2, Y0 + 36, vi ? "tổng lượng xà phòng, mmol/L" : "all the soap, mmol/L");
    },
  };
})());
