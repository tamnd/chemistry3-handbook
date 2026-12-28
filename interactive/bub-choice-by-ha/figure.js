/* T6, chapter 12: the rate in one cubic metre of two model vessels against the Hatta number, with two bars for the chosen number. See figure.yaml. */
chbFigure("bub-choice-by-ha", (function () {
  var W = 440, H = 290, L = 52, R = 262, TOP = 40, FOOT = 228, TANK = "#1864AB", REACT = "#2B7A3D", D = 2e-9, KM = 1e-4;
  function rate(h, a, liquid) {
    var k = h * h * KM * KM / D, behind = liquid / a - D / KM, s = Math.sinh(h), c = Math.cosh(h);
    return a * KM * h * (KM * h * s + k * behind * c) / (k * behind * s + KM * h * c);
  }
  function px(p) { return L + (R - L) * (p + 1.5) / 2.5; }
  function py(r) { return FOOT - (FOOT - TOP) * (Math.log(r) / Math.LN10 + 4) / 4; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = Math.pow(10, v.power);
      return { hatta: h, column: rate(h, 200, 0.9), films: rate(h, 500, 0.05), say: v.power < -0.675 ? "liquid" : v.power < -0.225 ? "near" : "surface" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], top = Math.max(m.column, m.films);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [[1e-4, 4], [1e-3, 3], [1e-2, 2], [1e-1, 1], [1, 0]].forEach(function (r) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(r[0])) + '" x2="' + R + '" y2="' + t.f2(py(r[0])) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(r[0]) + 4) + '" text-anchor="end">' + t.num(r[0], r[1]) + "</text>");
      });
      [[-1, "0.1", 1], [0, "1", 0], [1, "10", 0]].forEach(function (p) { out.push('<text class="num" x="' + t.f2(px(p[0])) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + t.num(+p[1], p[2]) + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/>');
      out.push('<path class="axis" stroke-dasharray="3 4" d="M' + t.f2(px(v.power)) + " " + FOOT + "V" + t.f2(py(top)) + '"/>');
      [[200, 0.9, TANK, "", m.column], [500, 0.05, REACT, ' stroke-dasharray="7 4"', m.films]].forEach(function (one) {
        var d = "", i, p;
        for (i = 0; i <= 100; i++) { p = -1.5 + i / 40; d += (d ? "L" : "M") + t.f2(px(p)) + " " + t.f2(py(rate(Math.pow(10, p), one[0], one[1]))); }
        out.push('<path fill="none" stroke="' + one[2] + '" stroke-width="2.6"' + one[3] + ' d="' + d + '"/>');
        out.push('<circle class="dot" cx="' + t.f2(px(v.power)) + '" cy="' + t.f2(py(one[4])) + '" r="5"/>');
      });
      out.push('<text class="lab" x="6" y="18" text-anchor="start">' + (vi ? "tốc độ chia cho nồng độ ở bề mặt, 1/s" : "rate over concentration at the skin, 1/s") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "số Hatta" : "Hatta number") + "</text>");
      [[312, m.column, TANK, vi ? ["tháp", "sủi bọt"] : ["bubble", "column"]], [394, m.films, REACT, vi ? ["tháp", "có màng"] : ["column", "with a film"]]].forEach(function (b) {
        var tall = 150 * b[1] / top;
        out.push('<rect x="' + (b[0] - 19) + '" y="' + t.f2(FOOT - tall) + '" width="38" height="' + t.f2(tall) + '" fill="' + b[2] + '" fill-opacity="0.6" stroke="' + b[2] + '" stroke-width="1.4"/>');
        out.push('<text class="num" x="' + b[0] + '" y="' + t.f2(FOOT - tall - 8) + '" text-anchor="middle">' + t.num(b[1], 4) + "</text>");
        out.push('<text class="lab" x="' + b[0] + '" y="' + (FOOT + 18) + '" text-anchor="middle">' + b[3][0] + "</text>");
        out.push('<text class="lab" x="' + b[0] + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + b[3][1] + "</text>");
      });
      out.push('<path class="axis" d="M280 ' + FOOT + 'H428"/>');
      out.push('<text class="lab" x="428" y="' + (FOOT + 54) + '" text-anchor="end">' + (vi ? "cột cao nhất luôn vẽ cao như nhau" : "the higher bar is always drawn full") + "</text>");
      return out.join("");
    },
  };
})());
