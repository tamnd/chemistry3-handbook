/* S13, chapter 5: the energy of one packet of light from its wavelength; see figure.yaml. */
chbFigure("packet-calculator", (function () {
  var W = 400, H = 260, X0 = 44, X1 = 384, Y0 = 200, Y1 = 58, LO = 380, HI = 720, ELO = 1.5, EHI = 3.4;

  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function px(w) { return X0 + (X1 - X0) * (w - LO) / (HI - LO); }
  function py(e) { return Y0 - (Y0 - Y1) * (e - ELO) / (EHI - ELO); }
  // an approximate colour of the wavelength w in nm, as in figs/S13/_s13_lines.py
  function colour(w) {
    var c = w < 440 ? [(440 - w) / 60, 0, 1] : w < 490 ? [0, (w - 440) / 50, 1] : w < 510 ? [0, 1, (510 - w) / 20] :
      w < 580 ? [(w - 510) / 70, 1, 0] : w < 645 ? [1, (645 - w) / 65, 0] : [1, 0, 0];
    return "#" + c.map(function (x) { return ("0" + Math.round(255 * Math.pow(Math.max(0, x), 0.8)).toString(16)).slice(-2); }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.wave;
      return { energy: 1240 / w, say: w < 436 ? "violet" : w < 495 ? "blue" : w < 566 ? "green" : w < 590 ? "yellow" : w < 622 ? "orange" : "red" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "";
      // the wave itself, 1500 nm of it over the whole width
      for (k = 0; k <= 170; k++) {
        d += (k ? "L" : "M") + t.f2(X0 + 2 * k) + " " + t.f2(24 - 11 * Math.cos(2 * Math.PI * (k / 170) * 1500 / v.wave));
      }
      out.push('<path d="' + d + '" fill="none" stroke="' + colour(v.wave) + '" stroke-width="3"/>');
      [2, 3].forEach(function (e) {
        out.push('<line stroke="currentColor" stroke-opacity="0.25" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(py(e)) + '" y2="' + t.f2(py(e)) + '"/>');
        out.push(text("lab", X0 - 8, t.f2(py(e) + 4), String(e), "end"));
      });
      for (k = 0; k < 68; k++) {
        var a = LO + 5 * k, b = a + 5;
        out.push('<line stroke="' + colour(a + 2.5) + '" stroke-width="4" x1="' + t.f2(px(a)) + '" y1="' + t.f2(py(1240 / a)) + '" x2="' + t.f2(px(b)) +
          '" y2="' + t.f2(py(1240 / b)) + '"/>');
      }
      out.push('<line stroke="currentColor" stroke-dasharray="4 3" x1="' + t.f2(px(v.wave)) + '" x2="' + t.f2(px(v.wave)) + '" y1="' + Y0 + '" y2="' + t.f2(py(m.energy)) + '"/>');
      out.push('<line stroke="currentColor" stroke-dasharray="4 3" x1="' + X0 + '" x2="' + t.f2(px(v.wave)) + '" y1="' + t.f2(py(m.energy)) + '" y2="' + t.f2(py(m.energy)) + '"/>');
      out.push('<circle fill="currentColor" r="5" cx="' + t.f2(px(v.wave)) + '" cy="' + t.f2(py(m.energy)) + '"/>');
      out.push('<line stroke="currentColor" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>');
      out.push('<line stroke="currentColor" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      [400, 500, 600, 700].forEach(function (w) {
        out.push('<line stroke="currentColor" x1="' + t.f2(px(w)) + '" x2="' + t.f2(px(w)) + '" y1="' + Y0 + '" y2="' + (Y0 + 5) + '"/>');
        out.push(text("lab", t.f2(px(w)), Y0 + 20, String(w)));
      });
      out.push(text("lab", (X0 + X1) / 2, Y0 + 40, vi ? "bước sóng, nm" : "wavelength, nm"));
      out.push(text("lab", X0 + 6, Y1 - 4, vi ? "năng lượng của một gói, eV" : "energy of one packet, eV", "start"));
      return out.join("");
    },
  };
})());
