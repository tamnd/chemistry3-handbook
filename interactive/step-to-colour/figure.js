/* E1, chapter 11: an electron falls down a step in a crystal, and the height of the step is the colour; see figure.yaml. The
   still picture is figs/E1/e1-11-height-to-colour.py. */
chbFigure("step-to-colour", (function () {
  var W = 400, H = 232, MINUS = "#1D4ED8", HC = 1240, Y0 = 186, S = 40;
  var BANDS = [[400, "uv", "#6B7280"], [440, "violet", "#6D28D9"], [500, "blue", "#1D4ED8"], [565, "green", "#15803D"], [590, "yellow", "#A16207"], [625, "orange", "#C2410C"], [701, "red", "#BE123C"], [9999, "ir", "#6B7280"]];
  var NAME = { violet: ["violet", "tím"], blue: ["blue", "lam"], green: ["green", "lục"], yellow: ["yellow", "vàng"], orange: ["orange", "cam"], red: ["red", "đỏ"] };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function band(w) { for (var i = 0; ; i++) if (w < BANDS[i][0]) return BANDS[i]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var w = HC / v.e, b = band(w)[1]; return { wave: w, colour: b, say: b === "ir" || b === "uv" ? b : "seen" }; },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", b = band(m.wave), hex = b[2], y = Y0 - S * v.e, i, x, d = "", seen = m.say === "seen", at;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= 4; i++) out.push('<path d="M40 ' + (Y0 - S * i) + 'h118" stroke-width="0.5" ' + ink("stroke", "#9CA3AF") + "/>", '<text class="num" x="34" y="' + (Y0 - S * i + 4) + '" text-anchor="end">' + i + "</text>");
      out.push('<text class="num" x="14" y="13">' + (vi ? "Năng lượng (eV)" : "Energy (eV)") + "</text>");
      out.push('<path d="M56 ' + Y0 + "h86M56 " + t.f2(y) + 'h86" stroke-width="7" ' + ink("stroke", hex) + "/>");
      out.push('<path d="M80 ' + t.f2(y + 6) + "V" + (Y0 - 6) + "M75 " + (Y0 - 13) + "L80 " + (Y0 - 6) + 'l5 -7" fill="none" stroke-width="2" ' + ink("stroke", "#1F2937") + "/>");
      out.push('<circle cx="80" cy="' + t.f2(y) + '" r="7" fill="' + MINUS + '"/><path d="M76 ' + t.f2(y) + 'h8" stroke="#fff" stroke-width="1.5"/>');
      for (x = 0; x <= 120; x += 1) d += (x ? "L" : "M") + (112 + x) + " " + t.f2(118 + 8 * Math.min(1, (120 - x) / 14) * Math.sin((2 * Math.PI * x) / (m.wave / 20)));
      out.push('<path d="' + d + '" fill="none" stroke-width="2.4" ' + ink("stroke", hex) + (seen ? "" : ' stroke-dasharray="5 3"') + "/>");
      out.push('<path d="M232 112l10 6l-10 6" fill="none" stroke-width="2.4" ' + ink("stroke", hex) + "/>");
      out.push('<circle cx="312" cy="86" r="42" fill="' + (seen ? hex : "none") + '" fill-opacity="0.75" stroke-width="1.4" ' + ink("stroke", "#374151") + (seen ? "" : ' stroke-dasharray="5 4"') + "/>");
      out.push(text("lab", 312, 146, seen ? NAME[m.colour][vi ? 1 : 0] : (vi ? "mắt không thấy" : "no eye sees it")));
      // the place on the line of the wavelengths, from 300 to 1100 nm
      at = function (w) { return 190 + (w - 300) * 0.24; };
      for (i = 1; i < 7; i++) out.push('<rect x="' + t.f2(at(BANDS[i - 1][0])) + '" y="178" width="' + t.f2(at(Math.min(BANDS[i][0], 700)) - at(BANDS[i - 1][0])) + '" height="12" fill="' + BANDS[i][2] + '" fill-opacity="0.8"/>');
      out.push('<path d="M190 190H384" stroke-width="1.2" ' + ink("stroke", "#374151") + "/>");
      for (i = 400; i <= 1000; i += 200) out.push(text("num", at(i), 205, i));
      out.push('<path d="M' + t.f2(at(m.wave)) + ' 192V168l-5 -8h10l-5 8" stroke-width="1.6" ' + ink("stroke", "#1F2937") + "/>");
      out.push(text("num", 287, 223, vi ? "bước sóng (nm)" : "wavelength (nm)"), text("num", 99, 206, vi ? "tầng dưới" : "lower floor"));
      return out.join("");
    },
  };
})());
