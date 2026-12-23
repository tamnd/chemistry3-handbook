/* E1, chapter 8: the light that a yellowed cloth sends back between 400 and 700 nm. The brightener adds a blue band, in proportion to the dye on the
   cloth and to the ultraviolet light of the lamp. The shirt at the right has the colour of the two curves, made stronger. See figure.yaml. */
chbFigure("blue-from-ultraviolet", (function () {
  var W = 400, H = 225, X0 = 44, X1 = 290, Y0 = 180, Y1 = 34, INK = "#5A6470", BROWN = "#B45309", BLUE = "#1D4ED8";
  var WORDS = { en: ["wavelength, nm", "light that comes back, %", "all that arrives", "the cloth"], vi: ["bước sóng, nm", "ánh sáng phản hồi, %", "toàn bộ ánh sáng tới", "tấm vải"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function cloth(x) { return 91 - 24 * Math.exp(-Math.pow((x - 400) / 62, 2)); }
  function added(x, v) { return 34 * v.dye * v.uv / 1e4 * Math.exp(-Math.pow((x - 440) / 24, 2)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var blue = cloth(440) + added(440, v);
      return { blue: blue, yellow: cloth(580) + added(580, v), say: v.dye === 0 ? "bare" : v.uv === 0 ? "lamp" : blue > 100 ? "over" : "some" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function x(nm) { return X0 + (X1 - X0) * (nm - 400) / 300; }
      function y(part) { return Y0 - (Y0 - Y1) * (part - 50) / 65; }
      function line(f) { var d = "", k; for (k = 0; k <= 150; k++) d += (k ? "L" : "M") + x(400 + 2 * k).toFixed(1) + " " + y(f(400 + 2 * k)).toFixed(1); return d; }
      [60, 80, 100].forEach(function (p) {
        out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + y(p) + '" y2="' + y(p) + '" stroke-width="' + (p === 100 ? 1.2 : 0.6) + '"' + (p === 100 ? ' stroke-dasharray="6 4"' : "") + ' style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="' + (X0 - 6) + '" y="' + (y(p) + 4) + '" text-anchor="end">' + p + "</text>");
      });
      out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '" stroke-width="1.6" style="' + ink("stroke", INK) + '"/>');
      [400, 500, 600, 700].forEach(function (nm) { out.push('<text class="lab" x="' + x(nm) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + nm + "</text>"); });
      out.push('<path d="' + line(cloth) + '" fill="none" stroke-width="2.2" style="' + ink("stroke", BROWN) + '"/>');
      out.push('<path d="' + line(function (nm) { return cloth(nm) + added(nm, v); }) + '" fill="none" stroke-width="2.4" stroke-dasharray="2 3" style="' + ink("stroke", BLUE) + '"/>');
      out.push('<text class="lab" x="' + X0 + '" y="18">' + words[1] + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="' + (y(100) - 6) + '" text-anchor="end">' + words[2] + "</text>");
      out.push('<text class="lab" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 36) + '" text-anchor="middle">' + words[0] + "</text>");
      /* The difference between yellow and blue, three times as strong as the eye would see it: a warm tint below zero, a cool one above. */
      var tint = Math.max(-1, Math.min(1, (m.blue - m.yellow) / 18)), a = tint < 0 ? [250, 222, 150] : [206, 224, 255], s = Math.abs(tint);
      var rgb = a.map(function (q) { return Math.round(255 - (255 - q) * s); }).join(",");
      out.push('<path d="M326 62 L340 54 Q350 64 360 54 L374 62 L390 86 L376 95 L370 88 V150 H330 V88 L324 95 L310 86 Z" stroke-width="1.6" stroke-linejoin="round" style="fill:rgb(' + rgb + ");" + ink("stroke", INK) + '"/>');
      out.push('<text class="lab" x="350" y="' + (Y0 - 10) + '" text-anchor="middle">' + words[3] + "</text>");
      return out.join("");
    },
  };
})());
