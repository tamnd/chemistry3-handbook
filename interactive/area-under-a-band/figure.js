/* P9, chapter 3: the way in of the green protein, and the area from an edge that you choose; see figure.yaml. */
chbFigure("area-under-a-band", (function () {
  var W = 460, H = 280, X0 = 34, X1 = 446, FOOT = 220, TOP = 40, LEFT = 18000, RIGHT = 31500, GREEN = "#15803D", ORANGE = "#B45309";
  // Heights of the excitation spectrum of EGFP, every 2 nm from 320 to 560; TAIL is the area beyond 560 nm.
  var E = [.0391,.0353,.0348,.0317,.0321,.0308,.0299,.0312,.0322,.0326,.0348,.0357,.0374,.0412,.0438,.049,.0512,.0539,.059,.0646,.0685,.0729,.0798,.0841,.0909,.0955,.1002,.1078,.1123,.1174,.125,.1296,.1349,.1393,.1442,.148,.1541,.1582,.1622,.1651,.1683,.17,.171,.1732,.1763,.1776,.1818,.1858,.1901,.1967,.2028,.2079,.2147,.2218,.2299,.2408,.2518,.2661,.2832,.3018,.3248,.3496,.3766,.4072,.4393,.4734,.508,.5431,.5785,.6119,.6438,.6744,.7018,.7277,.7524,.7771,.8017,.8286,.8561,.8846,.9151,.9436,.9691,.9885,.9982,.9969,.9797,.9442,.8904,.8188,.7346,.6399,.5428,.4459,.3548,.2747,.2042,.1469,.1015,.0686,.0454,.0307,.0212,.0157,.0122,.0093,.0073,.0059,.0054,.0048,.0044,.0056,.0054,.0046,.0057,.0059,.0049,.0044,.0044,.0046,.0054], TAIL = 40.8;
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function big(n) { return String(n).replace(/(\d)(\d{3})$/, "$1,$2"); }
  function X(v) { return X0 + (X1 - X0) * (v - LEFT) / (RIGHT - LEFT); }
  function Y(h) { return FOOT - (FOOT - TOP) * h / 3; }
  function point(k) { var l = 320 + 2 * k; return [1e7 / l, 55900 * E[k] * l / 1e7]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var area = TAIL, k, first = Math.round((v.edge - 320) / 2);
      for (k = first; k < E.length - 1; k++) area += 55900 * (E[k] / (320 + 2 * k) + E[k + 1] / (322 + 2 * k));
      var rate = 2.88e-9 * 1.33 * 1.33 * 6.798e12 * area / 1e8;
      return { area: area, rate: rate, wait: 10 / rate, say: v.edge < 380 ? "far" : v.edge <= 440 ? "close" : "cut" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', line = "", room = "", first = Math.round((v.edge - 320) / 2), k, p;
      [1, 2, 3].forEach(function (g) { out += '<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(g)) + '" y2="' + t.f2(Y(g)) + '"/>' + text("num", X0 - 6, Y(g) + 4, g, "end"); });
      for (k = 0; k < E.length; k++) { p = point(k); if (p[0] < LEFT) break; line += (k ? "L" : "M") + X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); if (k >= first) room += "L" + X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }
      var x = X(1e7 / v.edge);
      out += '<path d="M' + x.toFixed(1) + " " + FOOT + room + "L" + X0 + " " + FOOT + 'z" style="fill:' + ink(GREEN) + ';fill-opacity:0.25"/><path d="' + line + '" style="fill:none;stroke:' + ink(GREEN) + ';stroke-width:2.2"/>';
      out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + FOOT + '" y2="' + FOOT + '"/>';
      [18000, 21000, 24000, 27000, 30000].forEach(function (g) { out += '<line class="axis" x1="' + t.f2(X(g)) + '" x2="' + t.f2(X(g)) + '" y1="' + FOOT + '" y2="' + (FOOT + 4) + '"/>' + text("num", X(g), FOOT + 18, big(g)); });
      out += '<line x1="' + t.f2(x) + '" x2="' + t.f2(x) + '" y1="' + (TOP + 14) + '" y2="' + FOOT + '" style="stroke:' + ink(ORANGE) + ';stroke-width:1.8;stroke-dasharray:5 3"/>' + text("lab", Math.min(x, X1 - 34), TOP + 8, v.edge + " nm", "middle", ORANGE);
      return out + text("lab", X0, 20, vi ? "ε / số sóng, L/mol" : "ε / wavenumber, L/mol", "start") + text("lab", (X0 + X1) / 2, FOOT + 44, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹");
    }
  };
})());
