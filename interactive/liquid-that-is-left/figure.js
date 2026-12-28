/* E3, chapter 1: sugar water in the freezer. Left the cup with its ice, right the liquid against the temperature; see figure.yaml. */
chbFigure("liquid-that-is-left", (function () {
  var W = 460, H = 250, X0 = 178, X1 = 436, Y0 = 200, Y1 = 34, WATER = 62, COLD = -20, BLUE = "#0369A1", OCHRE = "#B45309", GREY = "#6B7280", INK = "#1F2328";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function liquid(v, temp) { var n = v.sugar / 342.3; return -temp <= 1.86 * n / 0.062 ? WATER : 1860 * n / -temp; }
  function px(c) { return X0 + (X1 - X0) * c / COLD; }
  function py(g) { return Y0 - (Y0 - Y1) * g / 70; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = liquid(v, v.temp), begin = 1.86 * v.sugar / 342.3 / 0.062;
      return { liquid: g, ice: WATER - g, begin: -begin, share: 100 * v.sugar / (v.sugar + g), say: -v.temp <= begin ? "none" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", c, k, x = px(v.temp), y = py(m.liquid);
      var full = 1.35 * (WATER + 40), low = Y0 - 1.35 * (m.liquid + v.sugar), top = low - 1.35 * m.ice, i, a, n = Math.round(v.sugar / 2.5);
      out += '<rect x="28" y="' + t.f2(low) + '" width="90" height="' + t.f2(Y0 - low) + '" fill="' + BLUE + '" fill-opacity="0.16"/>';
      if (m.ice > 0.05) out += '<rect x="29" y="' + t.f2(top) + '" width="88" height="' + t.f2(low - top) + '" fill="#DBEAFE" fill-opacity="0.75" stroke-width="1.2" ' + ink("stroke", BLUE) + "/>";
      for (i = 0; i < n; i += 1) {                                                                                  // one dot for 2.5 g of sugar
        a = (i * 0.618034) % 1;
        out += '<circle r="3.2" ' + ink("fill", OCHRE) + ' cx="' + t.f2(35 + 76 * a) + '" cy="' + t.f2(low + 5 + (Y0 - low - 10) * (i + 0.5) / n) + '"/>';
      }
      out += '<path fill="none" stroke-width="2" ' + ink("stroke", INK) + ' d="M28 ' + t.f2(Y0 - full - 8) + "V" + Y0 + "H118V" + t.f2(Y0 - full - 8) + '"/>';
      out += text("num", 73, Y0 + 18, m.ice > 0.05 ? (vi ? "nước đá và si-rô" : "ice and syrup") : (vi ? "si-rô" : "syrup"));
      for (k = 0; k <= 60; k += 20) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 6, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k >= COLD; k -= 5) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 18, t.num(k, 0));
      for (c = 0; c >= COLD; c -= 0.1) d += (d ? "L" : "M") + t.f2(px(c)) + " " + t.f2(py(liquid(v, c)));
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", BLUE) + ' d="' + d + '"/>';
      out += line("", x, Y0, x, y, ' stroke-width="1" ' + ink("stroke", GREY)) + '<circle r="5" ' + ink("fill", OCHRE) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>';
      return out + text("num", X0 - 22, 16, vi ? "nước lỏng, g" : "liquid water, g", "start") + text("num", (X0 + X1) / 2, 240, vi ? "nhiệt độ, °C" : "temperature, °C");
    },
  };
})());
