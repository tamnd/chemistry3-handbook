/* M3, chapter 5: what more mass does to the stiffness of a pulled rod, a bent pole and a bent plate. S = m, m^2 or m^3, a model. */
chbFigure("free-size-decides", (function () {
  var W = 440, H = 270, L = 252, R = 424, TOP = 38, FOOT = 212, STEEL = "#4B5563", BLUE = "#1D4ED8";

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function px(m) { return L + (R - L) * m / 2; }
  function py(s) { return FOOT - (FOOT - TOP) * s / 8; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { stiffness: Math.pow(v.mass, v.part), enough: Math.pow(2, 1 / v.part), say: v.part === 1 ? "rod" : v.part === 2 ? "pole" : "plate" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, n, j, d, x, q;
      function section(cx, mass, hex) {
        if (v.part < 3) {
          q = 20 * Math.sqrt(mass);
          return '<circle cx="' + cx + '" cy="166" r="' + t.f2(q) + '" style="' + ink("fill", hex, 40) + ";" + ink("stroke", hex) + ';stroke-width:1.4"/>';
        }
        q = 14 * mass;
        return '<rect x="' + (cx - 40) + '" y="' + t.f2(166 - q / 2) + '" width="80" height="' + t.f2(q) + '" style="' + ink("fill", hex, 40) + ";" + ink("stroke", hex) + ';stroke-width:1.4"/>';
      }
      function arrow(x1, y1, x2, y2) {
        var a = Math.atan2(y2 - y1, x2 - x1), c = 8;
        return '<path fill="none" d="M' + x1 + " " + y1 + "L" + x2 + " " + y2 + "M" + t.f2(x2 - c * Math.cos(a - 0.5)) + " " + t.f2(y2 - c * Math.sin(a - 0.5)) + "L" + x2 + " " + y2 +
          "L" + t.f2(x2 - c * Math.cos(a + 0.5)) + " " + t.f2(y2 - c * Math.sin(a + 0.5)) + '" style="' + ink("stroke", BLUE) + ';stroke-width:2"/>';
      }
      /* The part from its side, with the load. */
      out.push('<text class="lab" x="108" y="18" text-anchor="middle">' + (vi ? ["thanh bị kéo", "cây sào bị uốn", "tấm bị uốn"] : ["a rod, pulled", "a pole, bent", "a plate, bent"])[v.part - 1] + "</text>");
      n = v.part === 3 ? 6 : 10;
      out.push('<rect x="48" y="' + (70 - n / 2) + '" width="120" height="' + n + '" style="' + ink("fill", STEEL, 40) + ";" + ink("stroke", STEEL) + ';stroke-width:1.2"/>');
      if (v.part === 1) {
        out.push(arrow(44, 70, 12, 70) + arrow(172, 70, 204, 70));
      } else {
        out.push(arrow(108, 30, 108, 62));
        for (k = 0; k < 2; k++) {
          x = 58 + 100 * k;
          out.push('<path class="axis" fill="none" d="M' + x + " " + (70 + n / 2) + "l-7 14h14z\"/>");
        }
      }
      /* The section before and after. */
      out.push(section(56, 1, STEEL) + section(160, v.mass, BLUE));
      out.push('<text class="num" x="56" y="218" text-anchor="middle">' + (vi ? "khối lượng 1" : "mass 1") + "</text>");
      d = String(v.mass);
      out.push('<text class="num" x="160" y="218" text-anchor="middle">' + (vi ? "khối lượng " + d.replace(".", ",") : "mass " + d) + "</text>");
      out.push('<text class="lab" x="108" y="246" text-anchor="middle">' + (vi ? "mặt cắt" : "the section") + "</text>");
      /* Stiffness against mass. */
      for (k = 0; k <= 8; k += 2) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(k)) + '" x2="' + R + '" y2="' + t.f2(py(k)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      for (k = 0; k <= 2; k++) {
        out.push('<text class="num" x="' + t.f2(px(k)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + k + "</text>");
      }
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="' + (L - 14) + '" y="18" text-anchor="start">' + (vi ? "độ cứng" : "stiffness") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "khối lượng" : "mass") + "</text>");
      for (n = 1; n <= 3; n++) {
        d = "M" + L + " " + FOOT;
        for (j = 1; j <= 40; j++) { d += "L" + t.f2(px(j / 20)) + " " + t.f2(py(Math.pow(j / 20, n))); }
        out.push('<path fill="none" d="' + d + '" style="' + (n === v.part ? ink("stroke", BLUE) + ";stroke-width:2.4" : ink("stroke", STEEL, 45) + ";stroke-width:1.2") + '"/>');
      }
      out.push('<circle class="dot-a" r="5" cx="' + t.f2(px(v.mass)) + '" cy="' + t.f2(py(m.stiffness)) + '"/>');
      return out.join("");
    },
  };
})());
