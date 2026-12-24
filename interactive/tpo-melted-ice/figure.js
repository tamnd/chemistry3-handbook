/* F6, chapter 5: pounds of melted ice become heat along a straight line. See figure.yaml. */
chbFigure("tpo-melted-ice", (function () {
  var W = 460, H = 262, X0 = 44, X1 = 330, Y0 = 212, Y1 = 26, MELT = 0.334, BLUE = "#1D4ED8", FIRE = "#D9480F", COAL = "#6B7280", ICE = "#7FB3D5";
  var FUEL = [["charcoal", "than củi", COAL, 96.5, 32.762], ["phosphorus", "phosphorus", FIRE, 100, 24.3], ["hydrogen", "hydrogen", BLUE, 295.59, 141.766]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function x(u) { return X0 + u / 450 * (X1 - X0); }
  function y(u) { return Y0 - u / 150 * (Y0 - Y1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = v.ice, near = function (at, d) { return Math.abs(u - at) <= d; };
      return { heat: MELT * u, water: u * v.fuel / 1000,
        say: u === 0 ? "none" : u >= 95 && u <= 101 ? "pair" : near(24.3 / MELT, 3) ? "phosphorus" : near(295.59, 4) ? "old" : near(141.766 / MELT, 4) ? "now" : "line" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", i;
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      for (i = 0; i <= 150; i += 50) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(y(i)) + '" x2="' + X1 + '" y2="' + t.f2(y(i)) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(y(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= 400; i += 100) {
        out.push('<line class="grid" x1="' + t.f2(x(i)) + '" y1="' + Y0 + '" x2="' + t.f2(x(i)) + '" y2="' + Y1 + '"/><text class="num" x="' + t.f2(x(i)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + i + "</text>");
      }
      out.push('<line class="ax" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="ax" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      words((X0 + X1) / 2, H - 12, vi ? "pound nước đá cho một pound nhiên liệu" : "pounds of ice for one pound of fuel", 'text-anchor="middle"');
      words(6, 15, "kJ/g");
      out.push('<line class="ax" stroke-width="1.6" x1="' + x(0) + '" y1="' + y(0) + '" x2="' + x(449) + '" y2="' + t.f2(y(449 * MELT)) + '"/>');
      FUEL.forEach(function (f) {
        out.push('<circle cx="' + t.f2(x(f[4] / MELT)) + '" cy="' + t.f2(y(f[4])) + '" r="4.5" ' + ink("fill", f[2]) + "/>");
        out.push('<circle cx="' + t.f2(x(f[3])) + '" cy="' + t.f2(y(f[3] * MELT)) + '" r="6.5" fill="none" stroke-width="2" ' + ink("stroke", f[2]) + "/>");
      });
      var p = x(v.ice), q = y(m.heat);
      out.push('<path d="M' + t.f2(p) + " " + Y0 + "V" + t.f2(q) + "H" + X0 + '" fill="none" stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", "#0F6868") + "/>");
      out.push('<path d="M' + t.f2(p) + " " + t.f2(q - 6) + "l6 6l-6 6l-6 -6Z" + '" ' + ink("fill", "#0F6868") + "/>");
      FUEL.forEach(function (f, k) {
        out.push('<circle cx="352" cy="' + (30 + 22 * k) + '" r="5" ' + ink("fill", f[2]) + "/>");
        words(364, 34 + 22 * k, vi ? f[1] : f[0]);
      });
      words(346, 102, vi ? "vòng tròn: 1789" : "ring: 1789");
      words(346, 120, vi ? "chấm đặc: ngày nay" : "full: today");
      // the jar under the inner ice: 9 kg fill it
      var full = 70, h = full * m.water / 9;
      out.push('<rect x="362" y="' + t.f2(Y0 - h) + '" width="56" height="' + t.f2(h) + '" fill="' + ICE + '"/><path class="ax" fill="none" d="M362 ' + (Y0 - full) + "V" + Y0 + "H418V" + (Y0 - full) + '"/>');
      words(390, Y0 + 17, vi ? "nước" : "water", 'text-anchor="middle"');
      return out.join("");
    },
  };
})());
