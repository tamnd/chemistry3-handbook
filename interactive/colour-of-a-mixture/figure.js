/* P5, chapter 9: two dyes in one glass, the light that passes, and its colour. The still picture is figs/P5/p5-09-colour-of-a-mixture.py. */
chbFigure("colour-of-a-mixture", (function () {
  var W = 460, H = 280, X0 = 48, X1 = 348, Y0 = 170, CARROT = "#C2410C", GREEN = "#0F766E";
  var ORANGE = [0.215, 0.254, 0.302, 0.37, 0.421, 0.47, 0.528, 0.602, 0.702, 0.755, 0.77, 0.805, 0.872, 0.958, 1, 0.961, 0.873, 0.802, 0.782, 0.804,
    0.798, 0.704, 0.548, 0.39, 0.235, 0.135, 0.079, 0.044, 0.024, 0.013, 0.016, 0.006, 0.015, 0.005, 0.01, 0.001, -0.008, 0.003, 0.005, 0.008, 0.006,
    0.006, 0.001, 0.007, 0.005, 0.008, 0.011, 0.002, 0.012, 0.005, 0.004, 0.007, 0.007, 0.012, 0.004, 0.008, 0.003, 0.006, 0.01, 0.005, 0.003, 0.003,
    0.004, -0, 0.01];
  var LEAF = [0.389, 0.389, 0.393, 0.463, 0.568, 0.626, 0.639, 0.641, 0.748, 0.946, 0.973, 0.575, 0.194, 0.066, 0.028, 0.016, 0.011, 0.01, 0.009,
    0.01, 0.012, 0.013, 0.015, 0.015, 0.016, 0.016, 0.018, 0.022, 0.027, 0.031, 0.034, 0.032, 0.029, 0.027, 0.025, 0.031, 0.04, 0.052, 0.06, 0.064,
    0.06, 0.05, 0.045, 0.059, 0.082, 0.103, 0.115, 0.119, 0.11, 0.092, 0.077, 0.079, 0.109, 0.187, 0.338, 0.6, 0.765, 0.587, 0.283, 0.09, 0.031,
    0.014, 0.008, 0.007, 0.004];
  var HUES = ["#5B0AD2", "#560CD7", "#500EDB", "#4B10DF", "#4612E3", "#4014E8", "#3B16EC", "#3618F0", "#301FF0", "#2B2BED", "#2636E9", "#2142E5",
    "#1C4DE1", "#1759DD", "#1264D9", "#0D70D6", "#087BD2", "#0387CE", "#008DC2", "#0090AD", "#009298", "#009483", "#00966F", "#00995A", "#009B45",
    "#009D31", "#0A9F24", "#1FA221", "#33A41D", "#47A719", "#5CAA15", "#70AC11", "#85AF0D", "#99B10A", "#ADB406", "#C2B602", "#CEB200", "#D1A700",
    "#D49D00", "#D79200", "#DA8700", "#DE7C00", "#E17100", "#E46600", "#E45F00", "#E25C00", "#E05900", "#DE5600", "#DB5300", "#D95000", "#D74D00",
    "#D54A00", "#D34700", "#D04400", "#CE4100", "#CC3E00", "#CA3B00", "#C73800", "#C53500", "#C33200"];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, extra) {
    return "<line " + extra + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  // the three answers of the eye: the fit of Wyman, Sloan and Shirley (2013) to the table of the CIE
  function hump(x, m, a, b) { var u = (x - m) / (x < m ? a : b); return Math.exp(-u * u / 2); }
  function eye(x) {
    return [1.056 * hump(x, 599.8, 37.9, 31) + 0.362 * hump(x, 442, 16, 26.7) - 0.065 * hump(x, 501.1, 20.4, 26.2),
      0.821 * hump(x, 568.8, 46.9, 40.5) + 0.286 * hump(x, 530.9, 16.3, 31.1), 1.217 * hump(x, 437, 11.8, 36) + 0.681 * hump(x, 459, 26, 13.8)];
  }
  // the colour behind a glass that lets the part pass(k) through at 380 + 5k nm; every wavelength of the lamp has the same energy
  function colour(pass) {
    var got = [0, 0, 0], all = [0, 0, 0], k, e;
    for (k = 0; k <= 64; k++) { e = eye(380 + 5 * k); [0, 1, 2].forEach(function (i) { got[i] += e[i] * pass(k); all[i] += e[i]; }); }
    return "#" + [[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.204, 1.057]].map(function (r) {
      function sum(a) { return r[0] * a[0] + r[1] * a[1] + r[2] * a[2]; }
      var s = Math.max(0, Math.min(1, sum(got) / sum(all)));
      s = s <= 0.0031308 ? 12.92 * s : 1.055 * Math.pow(s, 1 / 2.4) - 0.055;
      return ("0" + Math.round(255 * s).toString(16).toUpperCase()).slice(-2);
    }).join("");
  }
  function X(k) { return X0 + (X1 - X0) * (k - 4) / 60; }
  function Y(p) { return Y0 - 130 * p; }
  function pass(v, k) { return Math.min(1, Math.pow(10, -v.carrot * ORANGE[k] - v.green * LEAF[k])); }
  function road(v) {
    var out = [], k;
    for (k = 4; k <= 64; k++) out.push(X(k).toFixed(2) + "," + Y(pass(v, k)).toFixed(2));
    return out.join(" ");
  }
  function dark(hex, p) {
    return "rgb(" + [1, 3, 5].map(function (i) { return Math.round(parseInt(hex.slice(i, i + 2), 16) * Math.pow(p, 1 / 2.2)); }).join(",") + ")";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { blue: 100 * pass(v, 14), mid: 100 * pass(v, 34), red: 100 * pass(v, 56),
        say: v.carrot && v.green ? "both" : v.carrot ? "carrot" : v.green ? "green" : "empty" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = 0; k <= 4; k++) out.push(line(X0, Y(k / 4), X1, Y(k / 4), 'class="grid"'), text("num", X0 - 7, Y(k / 4) + 4, String(25 * k), "end"));
      out.push(line(X0, Y0, X1, Y0, 'class="axis"'), line(X0, Y0, X0, Y(1) - 6, 'class="axis"'));
      out.push('<polyline fill="none" stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", CARROT) + ' points="' + road({ carrot: v.carrot, green: 0 }) + '"/>');
      out.push('<polyline fill="none" stroke-width="1.4" stroke-dasharray="2 3" ' + ink("stroke", GREEN) + ' points="' + road({ carrot: 0, green: v.green }) + '"/>');
      out.push('<polyline class="line" fill="none" points="' + road(v) + '"/>');
      for (k = 0; k < 60; k++) out.push('<rect x="' + (X0 + 5 * k) + '" y="182" width="5.3" height="28" fill="' + dark(HUES[k], (pass(v, k + 4) + pass(v, k + 5)) / 2) + '"/>');
      for (k = 0; k <= 6; k++) out.push(line(X0 + 50 * k, 210, X0 + 50 * k, 214, 'class="axis"'), text("num", X0 + 50 * k, 227, String(400 + 50 * k)));
      out.push(text("lab", X0 + 4, 16, vi ? "phần ánh sáng đi qua, %" : "part of the light that passes, %", "start"));
      out.push(text("lab", (X0 + X1) / 2, 245, vi ? "bước sóng, nm" : "wavelength in nm"));
      out.push(line(X0, 264, X0 + 22, 264, 'stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", CARROT)), text("lab", X0 + 28, 268, vi ? "chất màu cà rốt" : "carrot dye", "start"));
      out.push(line(180, 264, 202, 264, 'stroke-width="1.4" stroke-dasharray="2 3" ' + ink("stroke", GREEN)), text("lab", 208, 268, vi ? "diệp lục a" : "chlorophyll a", "start"));
      out.push(line(304, 264, 326, 264, 'class="line"'), text("lab", 332, 268, vi ? "cả hai" : "both", "start"));
      out.push('<rect x="366" y="82" width="80" height="80" fill="#FFFFFF" stroke-width="1" stroke="#6B7280"/><rect x="376" y="92" width="60" height="60" fill="' + colour(function (i) { return pass(v, i); }) + '"/>');
      out.push(text("lab", 406, 52, vi ? "ly trên" : "the glass"), text("lab", 406, 70, vi ? "giấy trắng" : "on white paper"));
      out.push(text("lab", 406, 182, vi ? "tính toán" : "computed"));
      return out.join("");
    },
  };
})());
