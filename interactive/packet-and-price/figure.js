/* S13, chapter 6: light of a chosen wavelength falls into sodium vapour; see figure.yaml. The still picture is
   figs/S13/s13-06-threshold-light.py. */
chbFigure("packet-and-price", (function () {
  var W = 400, H = 226, PLUS = "#BE123C", MINUS = "#1D4ED8", BAR = "#0F6868", PRICE = 5.1391, HC = 1239.84198;
  var AT = [[62, 128], [104, 152], [146, 122], [178, 156]], X0 = 292, Y0 = 194, S = 24;
  var BANDS = [[430, "#6D28D9"], [490, "#1D4ED8"], [560, "#15803D"], [600, "#CA8A04"], [630, "#C2410C"], [701, "#BE123C"]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function ball(x, y, r, hex, sign) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + hex + '"/><path d="M' + (x - r * 0.55) + " " + y + "h" + r * 1.1 +
      (sign ? "M" + x + " " + (y - r * 0.55) + "v" + r * 1.1 : "") + '" stroke="#fff" stroke-width="1.6"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = HC / v.w, ok = e >= PRICE;
      return { packet: e, price: PRICE, ions: ok ? v.b : 0, say: ok ? "enough" : e > 0.93 * PRICE ? "near" : "small" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, k, x, d, y, hex = "#6B7280", seen = v.w >= 400;
      if (seen) for (i = BANDS.length - 1; i >= 0; i--) if (v.w < BANDS[i][0]) hex = BANDS[i][1];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k < v.b; k++) {
        y = 28 + 15 * k; d = "";
        for (x = 34; x <= 190; x += 1.5) d += (d ? "L" : "M") + t.f2(x) + " " + t.f2(y + 5 * Math.sin((2 * Math.PI * (x - 34)) / (v.w / 14)));
        out.push('<path d="' + d + '" fill="none" stroke-width="1.6" ' + ink("stroke", hex) + (seen ? "" : ' stroke-dasharray="5 2.5"') + "/>");
      }
      out.push(text("num", 112, 84, seen ? (vi ? "mắt nhìn thấy" : "the eye sees it") : (vi ? "mắt không nhìn thấy" : "the eye does not see it")));
      out.push('<rect x="24" y="94" width="184" height="84" rx="14" fill="#CA8A04" fill-opacity="0.1" stroke-width="1.4" ' + ink("stroke", "#374151") + "/>");
      out.push('<path d="M46 103H186M46 169H186" stroke-width="3" ' + ink("stroke", "#374151") + "/>");
      for (i = 0; i < 4; i++) {
        if (i < m.ions) out.push(ball(AT[i][0], AT[i][1], 9, PLUS, 1), ball(AT[i][0] + 19, AT[i][1] - 7, 5, MINUS, 0));
        else out.push('<circle cx="' + AT[i][0] + '" cy="' + AT[i][1] + '" r="9" fill="#fff" stroke-width="1.2" ' + ink("stroke", "#374151") + "/>");
      }
      out.push(text("lab", 116, 200, m.ions ? (vi ? "có dòng điện" : "a current flows") : (vi ? "không có dòng điện" : "no current")));
      // the packet beside the price
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="20"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="386" y2="' + Y0 + '"/>');
      for (i = 0; i <= 7; i++) out.push('<text class="num" x="' + (X0 - 5) + '" y="' + (Y0 - i * S + 4) + '" text-anchor="end">' + i + "</text>");
      out.push('<rect x="' + (X0 + 22) + '" y="' + t.f2(Y0 - m.packet * S) + '" width="34" height="' + t.f2(m.packet * S) + '" fill-opacity="' + (m.ions ? 0.9 : 0.45) + '" ' + ink("fill", BAR) + "/>");
      out.push('<path d="M' + X0 + " " + t.f2(Y0 - PRICE * S) + 'H386" fill="none" stroke-dasharray="6 3" stroke-width="1.5" ' + ink("stroke", PLUS) + "/>");
      out.push('<text class="num" x="386" y="' + t.f2(Y0 - PRICE * S + 13) + '" text-anchor="end">' + (vi ? "giá" : "price") + "</text>");
      out.push(text("num", X0 + 39, Y0 + 14, vi ? "một gói" : "one packet"));
      out.push('<text class="num" x="' + (X0 - 14) + '" y="14">' + (vi ? "Năng lượng (eV)" : "Energy (eV)") + "</text>");
      return out.join("");
    },
  };
})());
