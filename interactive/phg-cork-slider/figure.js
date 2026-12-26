/* F6, chapter 4: the cork of Guyton under water, with a density that you choose. See figure.yaml. */
chbFigure("phg-cork-slider", (function () {
  var W = 460, H = 262, BLUE = "#1D4ED8", WATER = "#7FB3D5", LEAD = "#9AA0AA", WOOD = "#C98A3C", CX = 104, CY = 40, ARM = 56, X0 = 262, X1 = 448, Y0 = 206, Y1 = 42;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function added(d) { return 6 / d - 6; }
  function x(d) { return X0 + d / 1.4 * (X1 - X0); }
  function y(n) { return Y0 - (n + 5) / 65 * (Y0 - Y1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = v.density, near = Math.abs(d - 1) < 0.005;
      return { push: 6 / d, added: near ? 0 : added(d), say: near ? "same" : d > 1 ? "sinks" : d < 0.165 ? "light" : d < 0.185 ? "guyton" : "float" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", i;
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function box(p, q, r, s, fill) { out.push('<rect x="' + t.f2(p) + '" y="' + t.f2(q) + '" width="' + t.f2(r) + '" height="' + t.f2(s) + '" fill="' + fill + '"/>'); }
      // the water, and the balance over it: the left side has the strip
      box(8, 88, 192, 146, WATER);
      out.push('<path class="ax" fill="none" stroke-width="2" d="M8 76V234H200V76"/>');
      var a = 0.3 * Math.max(-1, Math.min(1, m.added / 30)), dx = ARM * Math.cos(a), dy = ARM * Math.sin(a), size = 34;
      out.push('<line class="ax" stroke-width="3" x1="' + CX + '" y1="20" x2="' + CX + '" y2="' + CY + '"/>');
      out.push('<line class="ax" stroke-width="3" x1="' + t.f2(CX - dx) + '" y1="' + t.f2(CY - dy) + '" x2="' + t.f2(CX + dx) + '" y2="' + t.f2(CY + dy) + '"/><circle class="ax" cx="' + CX + '" cy="' + CY + '" r="4" fill="#fff"/>');
      [[CX - dx, CY - dy, 1], [CX + dx, CY + dy, 0]].forEach(function (s) {
        var strip = s[2] ? Math.min(26, 2.6 / v.density + 1) : 1, top = s[1] + 82;
        out.push('<line class="ax" x1="' + t.f2(s[0]) + '" y1="' + t.f2(s[1]) + '" x2="' + t.f2(s[0]) + '" y2="' + t.f2(top) + '"/>');
        box(s[0] - size / 2, top, size, 24, LEAD);
        box(s[0] - size / 2, top + 24 + strip, size, 24, LEAD);
        if (s[2]) box(s[0] - size / 2 - 5, top + 24, size + 10, strip, WOOD);
      });
      words(CX, 252, vi ? "miếng lót ở bên trái" : "the strip is on the left", 'text-anchor="middle"');
      // the curve
      for (i = 0; i <= 60; i += 20) out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(y(i)) + '" x2="' + X1 + '" y2="' + t.f2(y(i)) + '"/><text class="num" x="' + (X0 - 6) + '" y="' + t.f2(y(i) + 4) + '" text-anchor="end">' + i + "</text>");
      for (i = 0; i <= 2; i += 1) out.push('<line class="grid" x1="' + t.f2(x(i / 2)) + '" y1="' + Y0 + '" x2="' + t.f2(x(i / 2)) + '" y2="' + Y1 + '"/><text class="num" x="' + t.f2(x(i / 2)) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + t.num(i / 2, 1) + "</text>");
      out.push('<line class="ax" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="ax" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      var path = "";
      for (i = 20; i <= 280; i += 2) path += (path ? "L" : "M") + t.f2(x(i / 200)) + " " + t.f2(y(added(i / 200)));
      out.push('<path class="ax" fill="none" stroke-width="2" d="' + path + '"/>');
      out.push('<circle cx="' + t.f2(x(6 / 34)) + '" cy="' + t.f2(y(28)) + '" r="7" fill="none" stroke-width="2" ' + ink("stroke", BLUE) + "/>");
      words(x(6 / 34) + 13, y(28) + 1, vi ? "miếng bần của Guyton" : "the cork of Guyton", ink("fill", BLUE));
      out.push('<circle cx="' + t.f2(x(v.density)) + '" cy="' + t.f2(y(m.added)) + '" r="5" ' + ink("fill", "#0F6868") + "/>");
      words(238, 22, vi ? "grain cần thêm ở phía có miếng lót" : "grains to add on that side");
      words((X0 + X1) / 2, 246, vi ? "khối lượng riêng so với nước" : "density compared with water", 'text-anchor="middle"');
      return out.join("");
    },
  };
})());
