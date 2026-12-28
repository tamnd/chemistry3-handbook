/* P5, chapter 9: more double bonds in a row, and the colour of the solution. The still picture is figs/P5/p5-09-longer-row-redder.py. */
chbFigure("longer-row-redder", (function () {
  var W = 460, H = 300, X0 = 48, X1 = 338, EV_NM = 1239.842, BOX = 0.3760301, BAND = "#C2410C";
  var SEEN = [[2, 217], [3, 260], [4, 302], [5, 346], [6, 369], [11, 451], [12, 475], [15, 504]];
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
  function X(q) { return X0 + (X1 - X0) * q / 16.6; }
  function Y(nm) { return 246 - 0.27 * (nm - 150); }
  function gap(q) { return EV_NM / (1.913 + 8.603 / q); }
  function free(q) { var l = 0.123 * (2 * q - 1); return EV_NM * l * l / (BOX * (2 * q + 1)); }
  function road(f, from) {
    var out = [], q, nm;
    for (q = from; q <= 16.41; q += 0.1) { nm = f(q); if (nm < 960 && nm > 150) out.push(X(q).toFixed(2) + "," + Y(nm).toFixed(2)); }
    return out.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var nm = gap(v.row);
      return { wave: nm, photon: EV_NM / nm, free: free(v.row), say: v.row < 6 ? "none" : v.row < 8 ? "pale" : v.row < 11 ? "yellow" : v.row < 14 ? "orange" : "red" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var hue = colour(function (i) { var u = (EV_NM / (380 + 5 * i) - m.photon) / 0.55; return Math.pow(10, -Math.exp(-4 * Math.LN2 * u * u)); });
      for (k = 0; k < 60; k++) out.push('<rect x="' + X0 + '" y="' + Y(405 + 5 * k).toFixed(2) + '" width="' + (X1 - X0) + '" height="1.5" fill="' + HUES[k] + '" fill-opacity="0.3"/>');
      out.push(line(X0, Y(150), X1, Y(150), 'class="axis"'), line(X0, Y(150), X0, 24, 'class="axis"'));
      for (k = 2; k <= 16; k += 2) out.push(line(X(k), Y(150), X(k), Y(150) + 4, 'class="axis"'), text("num", X(k), Y(150) + 17, String(k)));
      for (k = 200; k <= 800; k += 200) out.push(line(X0 - 4, Y(k), X0, Y(k), 'class="axis"'), text("num", X0 - 7, Y(k) + 4, String(k), "end"));
      out.push('<polyline class="ref" fill="none" points="' + road(free, 2) + '"/>');
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", BAND) + ' points="' + road(gap, 2.6) + '"/>');
      SEEN.forEach(function (p) { out.push('<circle class="dot" cx="' + X(p[0]).toFixed(2) + '" cy="' + Y(p[1]).toFixed(2) + '" r="3"/>'); });
      out.push('<circle cx="' + X(v.row).toFixed(2) + '" cy="' + Y(m.wave).toFixed(2) + '" r="7" fill="none" stroke-width="2.4" ' + ink("stroke", BAND) + "/>");
      if (m.free < 960 && m.free > 150) out.push('<circle cx="' + X(v.row).toFixed(2) + '" cy="' + Y(m.free).toFixed(2) + '" r="4" fill="none" stroke-width="1.6" style="stroke:var(--ink, #1a1a1a)" stroke="#1a1a1a"/>');
      out.push(text("lab", X0 + 4, 14, vi ? "bước sóng của dải, nm" : "wavelength of the band, nm", "start"));
      out.push(text("lab", X(8.6), 62, vi ? "hộp tự do" : "free box", "end"));
      out.push(text("lab", X(13.2), Y(560), vi ? "hộp có khoảng cách" : "box with a gap", "middle", ink("fill", BAND)));
      out.push(text("lab", X(5.6), Y(236), vi ? "chấm: đo được" : "dots: measured", "start"));
      out.push(text("lab", (X0 + X1) / 2, 284, vi ? "số liên kết đôi trong một dãy" : "double bonds in one row"));
      out.push('<rect x="362" y="92" width="80" height="80" fill="#FFFFFF" stroke-width="1" stroke="#6B7280"/><rect x="372" y="102" width="60" height="60" fill="' + hue + '"/>');
      out.push(text("lab", 402, 62, vi ? "dung dịch trên" : "the solution"), text("lab", 402, 80, vi ? "giấy trắng" : "on white paper"));
      out.push(text("lab", 402, 192, vi ? "tính ra" : "computed", "middle"));
      return out.join("");
    },
  };
})());
