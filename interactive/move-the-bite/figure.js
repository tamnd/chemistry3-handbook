/* I2, chapter 5: one band moves through the visible light, and the figure computes the colour of the light that is left. See figure.yaml. */
chbFigure("move-the-bite", (function () {
  var W = 480, H = 240;
  function eye() {                                                    // the fit of Wyman, Sloan and Shirley (2013) to the eye of the CIE
    function g(w, m, a, b) { var u = (w - m) / (w < m ? a : b); return Math.exp(-0.5 * u * u); }
    var out = [], w;
    for (w = 380; w <= 780; w += 2) {
      out.push([w, 1.056 * g(w, 599.8, 37.9, 31) + 0.362 * g(w, 442, 16, 26.7) - 0.065 * g(w, 501.1, 20.4, 26.2),
        0.821 * g(w, 568.8, 46.9, 40.5) + 0.286 * g(w, 530.9, 16.3, 31.1), 1.217 * g(w, 437, 11.8, 36) + 0.681 * g(w, 459, 26, 13.8)]);
    }
    return out;
  }
  var EYE = eye();
  function linear(left) {                                              // left(w): the part of the light that is left; red, green, blue and the brightness
    var x = 0, y = 0, z = 0;
    EYE.forEach(function (e) { var t = left(e[0]); x += t * e[1]; y += t * e[2]; z += t * e[3]; });
    return [3.2406 * x - 1.5372 * y - 0.4986 * z, -0.9689 * x + 1.8758 * y + 0.0415 * z, 0.0557 * x - 0.204 * y + 1.057 * z, y];
  }
  var WHITE = linear(function () { return 1; });
  function colour(left) {
    return linear(left).slice(0, 3).map(function (v, i) {
      var s = Math.min(1, Math.max(0, v / WHITE[i]));
      return s <= 0.0031308 ? 12.92 * s : 1.055 * Math.pow(s, 1 / 2.4) - 0.055;
    });
  }
  function css(c) { return "rgb(" + c.map(function (v) { return Math.round(255 * v); }).join(",") + ")"; }
  function hue(c) {                                                    // degrees on the colour circle, and how full the colour is
    var hi = Math.max.apply(null, c), lo = Math.min.apply(null, c), d = hi - lo, h;
    if (!d) return [0, 0];
    h = hi === c[0] ? ((c[1] - c[2]) / d + 6) % 6 : hi === c[1] ? (c[2] - c[0]) / d + 2 : (c[0] - c[1]) / d + 4;
    return [60 * h, d / hi];
  }
  var STOPS = [[380, 60, 20, 110], [400, 76, 29, 149], [440, 37, 60, 220], [480, 14, 140, 210], [510, 16, 160, 90], [550, 90, 180, 30], [580, 235, 200, 20], [610, 240, 130, 20],
    [650, 215, 40, 35], [700, 130, 15, 20], [760, 60, 8, 12]];
  function light(w, part) {                                            // the colour of one kind of light on a page, darker when little of it is left
    var i = 1, f, p = Math.pow(part, 0.6);
    while (i < STOPS.length - 1 && w > STOPS[i][0]) i += 1;
    f = (w - STOPS[i - 1][0]) / (STOPS[i][0] - STOPS[i - 1][0]);
    return "rgb(" + [1, 2, 3].map(function (k) { var v = STOPS[i - 1][k] + f * (STOPS[i][k] - STOPS[i - 1][k]), d = [0, 16, 20, 24][k]; return Math.round(d + p * (v - d)); }).join(",") + ")";
  }
  function word(x, y, s, side) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
  function x(w) { return 20 + (w - 380) * 0.85; }                      // 380 nm to 760 nm
  function picture(a, layer, vi) {                                     // the hill, the rainbow behind it and the colour
    var left = function (w) { return Math.pow(10, -0.5 * layer * a(w)); }, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], w;
    for (w = 380; w <= 760; w += 4) pts.push(x(w).toFixed(1) + "," + (142 - 108 * a(w)).toFixed(1));
    out.push('<polygon points="20,142 ' + pts.join(" ") + ' 343,142" fill="#94A3B8" fill-opacity="0.35" stroke="none"/>',
      '<polyline points="' + pts.join(" ") + '" fill="none" stroke="#64748B" stroke-width="2.2"/>');
    for (w = 380; w < 760; w += 4) {
      out.push('<rect x="' + x(w).toFixed(1) + '" y="152" width="3.9" height="24" fill="' + light(w + 2, 1) + '"/>',
        '<rect x="' + x(w).toFixed(1) + '" y="184" width="3.9" height="24" fill="' + light(w + 2, left(w + 2)) + '"/>');
    }
    [400, 500, 600, 700].forEach(function (n) { out.push('<line x1="' + x(n) + '" y1="208" x2="' + x(n) + '" y2="214" stroke="#64748B" stroke-width="1.2"/>', word(x(n), 230, n)); });
    out.push(word(354, 170, vi ? "từ đèn" : "from the lamp", "start"), word(354, 202, vi ? "còn lại" : "what is left", "start"), word(182, 24, vi ? "ánh sáng bị lấy đi" : "light taken away"));
    out.push('<rect x="370" y="44" width="84" height="84" fill="' + css(colour(left)) + '" stroke="#64748B" stroke-width="1.2"/>', word(412, 34, vi ? "bạn thấy" : "you see"));
    return out.join("");
  }
  function band(v) { return function (w) { var u = (w - v.nm) / v.wide; return Math.exp(-4 * Math.log(2) * u * u); }; }
  function name(c) {
    var h = hue(c), n = [[18, "red"], [42, "orange"], [68, "yellow"], [160, "green"], [200, "bluegreen"], [255, "blue"], [285, "violet"], [332, "purple"], [361, "red"]], i = 0;
    if (h[1] < 0.1) return "white";
    while (h[0] >= n[i][0]) i += 1;
    return n[i][1] === "red" && h[1] < 0.55 ? "pink" : n[i][1];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = band(v), left = function (w) { return Math.pow(10, -0.5 * v.layer * a(w)); };
      return { wave: Math.round(1e7 / v.nm), kj: Math.round(119626.57 / v.nm), left: Math.round(100 * linear(left)[3] / WHITE[3]), say: name(colour(left)) };
    },
    draw: function (v, m, t) { return picture(band(v), v.layer, t.lang === "vi"); },
  };
})());
