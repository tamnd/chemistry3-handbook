/* F6, chapter 12: the need of the bread-eaters against all the land that Crookes found, for one yield. See figure.yaml. */
chbFigure("brd-move-the-yield", (function () {
  var W = 460, H = 270, X0 = 46, X1 = 446, Y0 = 220, Y1 = 34, P = 516.5, EACH = 4.5, LAND = 263, GROWTH = 0.0112, HIS = 12.7;
  var WHEAT = "#C98A0A", BLUE = "#1D4ED8", GREY = "#6B7280";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function x(year) { return X0 + (year - 1898) / 112 * (X1 - X0); }
  function y(acres) { return Y0 - acres / 400 * (Y0 - Y1); }
  function end(crop) { return 1898 + Math.log(LAND * crop / (P * EACH)) / Math.log(1 + GROWTH); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.crop, at = function (u) { return Math.abs(b - u) < 0.05; };
      return { need: P * EACH / b, year: end(b), say: at(HIS) ? "crookes" : at(11.9) ? "bare" : at(20) ? "wanted" : b < HIS ? "less" : b < 20 ? "more" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", i;
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function curve(crop, more) {
        var d = "", n, need;
        for (n = 0; n <= 112; n += 1) {
          need = P * EACH / crop * Math.pow(1 + GROWTH, n);
          if (need > 400) break;
          d += (n ? "L" : "M") + t.f2(x(1898 + n)) + " " + t.f2(y(need));
        }
        out.push('<path d="' + d + '" fill="none" ' + more + "/>");
      }
      for (i = 0; i <= 400; i += 100) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(y(i)) + '" x2="' + X1 + '" y2="' + t.f2(y(i)) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(y(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      [1900, 1920, 1940, 1960, 1980, 2000].forEach(function (a) {
        out.push('<line class="axis" x1="' + t.f2(x(a)) + '" y1="' + Y0 + '" x2="' + t.f2(x(a)) + '" y2="' + (Y0 + 4) + '"/><text class="num" x="' + t.f2(x(a)) + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + a + "</text>");
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      words(8, 18, vi ? "triệu mẫu Anh" : "million acres");
      out.push('<line x1="' + X0 + '" y1="' + t.f2(y(LAND)) + '" x2="' + X1 + '" y2="' + t.f2(y(LAND)) + '" stroke-width="2" stroke-dasharray="7 4" ' + ink("stroke", WHEAT) + "/>");
      curve(HIS, 'stroke-width="1.6" stroke-dasharray="3 3" ' + ink("stroke", GREY));
      curve(v.crop, 'stroke-width="2.8" ' + ink("stroke", BLUE));
      var p = x(m.year);
      out.push('<line x1="' + t.f2(p) + '" y1="' + t.f2(y(LAND)) + '" x2="' + t.f2(p) + '" y2="' + Y0 + '" stroke-width="1.4" stroke-dasharray="2 3" ' + ink("stroke", BLUE) + "/>");
      out.push('<rect x="' + t.f2(p - 5) + '" y="' + t.f2(y(LAND) - 5) + '" width="10" height="10" ' + ink("fill", BLUE) + "/>");
      words(p > 380 ? p - 7 : p + 7, Y0 - 8, String(Math.round(m.year)), 'font-weight="bold" text-anchor="' + (p > 380 ? "end" : "start") + '"');
      // the key stands above the graph
      out.push('<line x1="136" y1="14" x2="160" y2="14" stroke-width="2.8" ' + ink("stroke", BLUE) + '/><line x1="250" y1="14" x2="274" y2="14" stroke-width="1.6" stroke-dasharray="3 3" ' + ink("stroke", GREY) + "/>");
      words(166, 18, vi ? "cần, của bạn" : "need, yours");
      words(280, 18, vi ? "ở 12,7" : "at 12.7");
      out.push('<line x1="342" y1="14" x2="366" y2="14" stroke-width="2" stroke-dasharray="7 4" ' + ink("stroke", WHEAT) + "/>");
      words(372, 18, vi ? "tất cả đất" : "all the land");
      words((X0 + X1) / 2, H - 10, vi ? "năm" : "year", 'text-anchor="middle"');
      return out.join("");
    },
  };
})());
