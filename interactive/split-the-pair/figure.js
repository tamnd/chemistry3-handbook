/* Q1, chapter 8: two electrons in clouds of two sizes, in helium and in the ion of hydrogen; see figure.yaml. */
chbFigure("split-the-pair", (function () {
  var W = 460, H = 270, X0 = 250, X1 = 440, Y0 = 226, TOP = 186, CX = 104, CY = 118;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // The norm, the motion, and pull plus push of exp(-a r1 - b r2) + exp(-b r1 - a r2), eq:hli-split, with a = 1 + x and b = 1 - x.
  function lowest(x, Z) {
    var a = 1 + x, b = 1 - x, P = Math.PI;
    function s(p, q) { return 8 * P / Math.pow(p + q, 3); }
    function k(p, q) { return p * q / 2 * s(p, q); }
    function w(p, q) { return 4 * P / Math.pow(p + q, 2); }
    function push(p, q) { return 8 * P / Math.pow(p, 3) * (4 * P / (q * q) - 4 * P / Math.pow(p + q, 2) - 4 * P * p / Math.pow(p + q, 3)); }
    var n = 2 * (s(a, a) * s(b, b) + s(a, b) * s(a, b)), m = 2 * (k(a, a) * s(b, b) + k(b, b) * s(a, a) + 2 * k(a, b) * s(a, b));
    var u = -2 * Z * (w(a, a) * s(b, b) + w(b, b) * s(a, a) + 2 * w(a, b) * s(a, b)) + 2 * (push(2 * a, 2 * b) + push(a + b, a + b)), c = -u / (2 * m);
    return { energy: -u * u / (4 * m * n), tight: c * a, loose: c * b };       // both sizes are turned together to the lowest energy
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = lowest(v.split, v.protons);
      m.say = v.protons === 2 ? (v.split > 0.32 ? "too-far" : v.split < 0.27 ? "together" : "best") : m.energy > -0.5 ? "apart" : "holds";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', he = v.protons === 2, top = he ? -2.8 : -0.46, low = he ? -2.88 : -0.52, scale = he ? 46 : 12, i, e, y, up = false, pts = "";
      function px(x) { return X0 + (X1 - X0) * x / 0.8; }
      function py(e) { return Y0 - TOP * (e - low) / (top - low); }
      function ring(size, fill) { return '<circle fill-opacity="' + fill + '" ' + ink("fill", "#6D28D9") + ' cx="' + CX + '" cy="' + CY + '" r="' + t.f2(Math.min(95, scale / size)) + '"/>'; }
      out += ring(m.loose, 0.2) + ring(m.tight, 0.5);
      if (scale / m.loose > 95) {                                    // the loose cloud does not fit into the drawing
        out += '<circle fill="none" stroke-width="1.6" stroke-dasharray="5 4" ' + ink("stroke", "#6D28D9") + ' cx="' + CX + '" cy="' + CY + '" r="95"/>' + text("num", CX, 196, vi ? "lớn hơn hình vẽ" : "larger than drawn");
      }
      for (i = 0; i < v.protons; i++) out += '<circle fill="#0B1020" cx="' + (CX + (he ? 8 * i - 4 : 0)) + '" cy="' + CY + '" r="4.5"/>';
      out += line("axis", 24, 236, 24 + scale, 236) + line("axis", 24, 232, 24, 240) + line("axis", 24 + scale, 232, 24 + scale, 240) + text("num", 32 + scale, 240, "1 bohr", "start");
      out += text("lab", CX, 18, he ? (vi ? "helium" : "helium") : "H⁻");
      for (i = 0; i <= (he ? 4 : 3); i++) { e = low + 0.02 * i; out += line("grid", X0, py(e), X1, py(e)) + text("num", X0 - 6, py(e) + 4, "−" + t.num(-e, 2), "end"); }
      for (i = 0; i <= 4; i++) out += line("tick", px(i / 5), Y0 + 8, px(i / 5), Y0 + 12) + text("num", px(i / 5), Y0 + 26, t.num(i / 5, i ? 1 : 0));
      out += line("axis", X0, Y0 + 8, X1 + 6, Y0 + 8) + line("axis", X0, Y0 + 8, X0, 30);
      if (!he) out += line("", X0, py(-0.5), X1, py(-0.5), ' stroke-width="1.6" stroke-dasharray="5 4" ' + ink("stroke", "#1F2328")) + text("num", X1, py(-0.5) - 6, "H + e⁻", "end");
      for (i = 0; i <= 160; i++) {
        y = py(lowest(i / 200, v.protons).energy);
        if (y < 30) break;
        pts += (i ? "L" : "M") + t.f2(px(i / 200)) + " " + t.f2(y);
      }
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", "#1F2328") + ' d="' + pts + '"/>';
      y = py(m.energy);
      if (y >= 30) out += '<circle r="5" ' + ink("fill", "#B45309") + ' cx="' + t.f2(px(v.split)) + '" cy="' + t.f2(y) + '"/>';
      else out += '<path ' + ink("fill", "#B45309") + ' d="M' + t.f2(px(v.split)) + ' 27l-5 10h10z"/>';
      return out + text("num", X0 - 40, 18, vi ? "năng lượng, hartree" : "energy, hartree", "start") + text("num", X1 + 6, 266, vi ? "độ tách" : "split", "end");
    },
  };
})());
