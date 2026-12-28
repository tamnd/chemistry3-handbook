/* M3, chapter 5: a ruler on the map of solids. The line is E = height x rho^slope, and the index on it is M = height^(1/slope). Dots from data/M3/map-of-solids. */
chbFigure("pole-on-a-map", (function () {
  var W = 440, H = 290, L = 50, R = 424, TOP = 32, FOOT = 240, X0 = -1, X1 = Math.log10(20), Y0 = Math.log10(0.6), Y1 = Math.log10(2000),
    HEX = { m: "#4B5563", c: "#B45309", p: "#15803D", k: "#7C3AED", w: "#0369A1" }, RED = "#BE123C",
    SOLIDS = [
      ["St", "m", 7.86, 200], ["Al", "m", 2.71, 68.3], ["Ti", "m", 4.43, 110], ["Mg", "m", 1.77, 44.8],
      ["Cu", "m", 8.92, 110], ["Ao", "c", 3.98, 416], ["Gl", "c", 2.53, 63.15], ["Di", "c", 3.53, 1220],
      ["Pi", "w", 0.46, 9.2], ["Oa", "w", 0.76, 12.3], ["Ba", "w", 0.18, 3.4], ["CF", "k", 1.6, 181],
      ["GF", "k", 1.8, 28.16], ["PE", "p", 0.9498, 1.157], ["PC", "p", 1.21, 2.191], ["Ny", "p", 1.15, 2.93],
    ];

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function px(d) { return L + (R - L) * (d - X0) / (X1 - X0); }
  function py(e) { return FOOT - (FOOT - TOP) * (e - Y0) / (Y1 - Y0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var left = 0, k;
      for (k = 0; k < SOLIDS.length; k++) {
        if (Math.log10(SOLIDS[k][3]) > v.height + v.slope * Math.log10(SOLIDS[k][2])) { left += 1; }
      }
      return { index: Math.pow(10, v.height / v.slope), left: left, say: left > 9 ? "many" : left > 0 ? "few" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s, x, y, above, a, b;
      for (k = 0; k <= 3; k++) {
        y = t.f2(py(k));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(k) + 4) + '" text-anchor="end">' + ["1", "10", "100", "1000"][k] + "</text>");
      }
      for (k = -1; k <= 1; k++) {
        x = t.f2(px(k));
        out.push('<line class="grid" x1="' + x + '" y1="' + TOP + '" x2="' + x + '" y2="' + FOOT + '"/>');
        out.push('<text class="num" x="' + x + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + (k < 0 ? (vi ? "0,1" : "0.1") : k ? "10" : "1") + "</text>");
      }
      /* The ruler, cut at the edges of the paper. */
      a = Math.max(X0, (Y0 - v.height) / v.slope);
      b = Math.min(X1, (Y1 - v.height) / v.slope);
      out.push('<path d="M' + t.f2(px(a)) + " " + t.f2(py(v.height + v.slope * a)) + "L" + t.f2(px(b)) + " " + t.f2(py(v.height + v.slope * b)) +
        (b < X1 ? "" : "L" + R + " " + TOP) + "L" + L + " " + TOP + (a > X0 ? "L" + L + " " + FOOT : "") + 'Z" style="' + ink("fill", RED, 9) + '"/>');
      out.push('<line x1="' + t.f2(px(a)) + '" y1="' + t.f2(py(v.height + v.slope * a)) + '" x2="' + t.f2(px(b)) + '" y2="' + t.f2(py(v.height + v.slope * b)) + '" style="' + ink("stroke", RED) + ';stroke-width:2.4"/>');
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "mô đun, GPa" : "modulus, GPa") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "khối lượng riêng, g/cm³" : "density, g/cm³") + "</text>");
      for (k = 0; k < SOLIDS.length; k++) {
        s = SOLIDS[k];
        x = px(Math.log10(s[2]));
        y = py(Math.log10(s[3]));
        above = Math.log10(s[3]) > v.height + v.slope * Math.log10(s[2]);
        out.push('<circle r="' + (above ? 5 : 3.5) + '" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" style="' + ink("fill", HEX[s[1]], above ? 95 : 30) + '"/>');
        if (above && m.left < 10) {
          out.push('<text class="num" x="' + t.f2(x) + '" y="' + t.f2(y - 8) + '" text-anchor="middle">' + s[0] + "</text>");
        }
      }
      return out.join("");
    },
  };
})());
