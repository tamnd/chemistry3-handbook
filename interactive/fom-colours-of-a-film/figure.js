/* P8, chapter 12: the colour of a soap film against its thickness; see figure.yaml. */
chbFigure("fom-colours-of-a-film", (function () {
  var W = 470, H = 300, INDEX = 1.333, SHARE = 0.0204, WAVES = [], LAMP = [], EYE = [], k;
  var BARS = [["blue", 450, "#2563EB"], ["green", 550, "#15803D"], ["red", 650, "#B91C1C"]], X0 = 24, X1 = 446;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  /* The eye: the fit of Wyman, Sloan and Shirley (2013). The lamp: a glowing body of 6500 K. */
  function bell(x, m, a, b) { var u = (x - m) * (x < m ? a : b); return Math.exp(-0.5 * u * u); }
  function eye(w) {
    return [0.362 * bell(w, 442.0, 0.0624, 0.0374) + 1.056 * bell(w, 599.8, 0.0264, 0.0323) - 0.065 * bell(w, 501.1, 0.0490, 0.0382),
      0.821 * bell(w, 568.8, 0.0213, 0.0247) + 0.286 * bell(w, 530.9, 0.0613, 0.0322),
      1.217 * bell(w, 437.0, 0.0845, 0.0278) + 0.681 * bell(w, 459.0, 0.0385, 0.0725)];
  }
  for (k = 0; k < 176; k++) { WAVES.push(380 + 2 * k); LAMP.push(Math.pow(WAVES[k] * 1e-3, -5) / (Math.exp(1.4388e-2 / (WAVES[k] * 1e-9 * 6500)) - 1)); EYE.push(eye(WAVES[k])); }
  var M = [[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]];
  function rgb(light) {
    var xyz = [0, 1, 2].map(function (j) { return light.reduce(function (s, q, i) { return s + q * EYE[i][j]; }, 0); });
    return M.map(function (row) { return row[0] * xyz[0] + row[1] * xyz[1] + row[2] * xyz[2]; });
  }
  var WHITE = rgb(LAMP);
  function back(h, wave) { var s = Math.sin(2 * Math.PI * INDEX * h / wave); return 4 * SHARE * s * s; }
  function colour(h) {
    var c = rgb(LAMP.map(function (q, i) { return q * back(h, WAVES[i]); }));
    return "rgb(" + c.map(function (q, i) { return Math.round(255 * Math.pow(Math.max(0, Math.min(1, q / WHITE[i] / 0.0797)), 1 / 2.2)); }).join(",") + ")";
  }
  function X(h) { return X0 + (X1 - X0) * h / 600; }
  var strip = "";
  for (k = 0; k < 200; k++) strip += '<rect x="' + X(3 * k).toFixed(2) + '" y="222" width="' + ((X1 - X0) / 200 + 0.4).toFixed(2) + '" height="30" fill="' + colour(3 * k + 1.5) + '"/>';
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.thick;
      return { blue: 100 * back(h, 450), green: 100 * back(h, 550), red: 100 * back(h, 650), say: h < 30 ? "black" : h < 80 ? "grey" : h <= 110 ? "white" : h < 280 ? "first" : "later" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = X(v.thick), y0 = 176;
      out += text(94, 18, vi ? "màng này" : "this film") + '<circle cx="94" cy="108" r="74" fill="' + colour(v.thick) + '" stroke="currentColor" stroke-width="1.2"/>';
      out += text(330, 18, vi ? "phần ánh sáng quay lại" : "light that comes back") + line(210, y0, 446, y0) + line(210, y0, 210, 38);
      [0, 4, 8].forEach(function (q) { out += line(206, y0 - 16 * q, 210, y0 - 16 * q) + text(203, y0 - 16 * q + 4, q + " %", "end"); });
      BARS.forEach(function (b, i) {
        var h = 16 * m[b[0]], c = 250 + 76 * i;
        out += '<rect x="' + (c - 20) + '" y="' + (y0 - h).toFixed(1) + '" width="40" height="' + h.toFixed(1) + '" fill="' + b[2] + '"/>' + text(c, y0 + 16, b[1] + " nm");
      });
      out += strip + '<rect x="' + X0 + '" y="222" width="' + (X1 - X0) + '" height="30" fill="none" stroke="currentColor" stroke-width="0.8"/>';
      out += line(x, 214, x, 260, "stroke-width:2.6") + '<path d="M' + (x - 6).toFixed(1) + " 208 L" + (x + 6).toFixed(1) + " 208 L" + x.toFixed(1) + ' 217 Z" fill="currentColor"/>';
      [0, 100, 200, 300, 400, 500, 600].forEach(function (q) { out += text(X(q), 274, String(q)); });
      return out + text((X0 + X1) / 2, 293, vi ? "độ dày, nm" : "thickness, nm");
    },
  };
})());
