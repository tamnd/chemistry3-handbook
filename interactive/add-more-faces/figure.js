/* M3, chapter 9: light in front of a stack of fibre faces, with air, water or oil between the fibres. See figure.yaml. The still twin is figs/M3/m3-09-twenty-faces.py. */
chbFigure("add-more-faces", (function () {
  var W = 440, H = 260, X0 = 62, X1 = 390, Y0 = 212, Y1 = 32, SEE = [["air", 1, "#6B7280"], ["water", 1.333, "#1D4ED8"], ["oil", 1.47, "#A16207"]];
  function back(m) { return Math.pow((1.56 - m) / (1.56 + m), 2); }
  function passes(n, m) { var r = back(m); return 100 / (1 + n * r / (1 - r)); }
  function X(n) { return X0 + (X1 - X0) * n / 100; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 100; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(cls, x, y, s, anchor, extra) { return '<text class="' + cls + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.faces;
      return { air: passes(n, 1), water: passes(n, 1.333), oil: passes(n, 1.47), say: n === 0 ? "none" : n < 15 ? "few" : n <= 40 ? "paper" : "thick" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      for (i = 0; i <= 100; i += 20) {
        out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(i) + '" y2="' + Y(i) + '" stroke="currentColor" stroke-opacity="' + (i ? 0.15 : 0.9) + '"/>');
        out.push(text("num", X0 - 6, Y(i) + 4, String(i), "end"), text("num", X(i), Y0 + 17, String(i)));
      }
      out.push('<line x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + (Y1 - 6) + '" stroke="currentColor"/>');
      out.push(text("lab", X0 - 40, 16, vi ? "ánh sáng đi qua, %" : "light that passes, %", "start"), text("lab", (X0 + X1) / 2, H - 10, vi ? "số mặt" : "number of faces"));
      out.push('<line x1="' + t.f2(X(v.faces)) + '" x2="' + t.f2(X(v.faces)) + '" y1="' + Y0 + '" y2="' + Y1 + '" stroke="currentColor" stroke-opacity="0.5" stroke-dasharray="4 3"/>');
      SEE.forEach(function (s, k) {
        var d = "", n, y = Y(passes(v.faces, s[1]));
        for (n = 0; n <= 100; n += 2) { d += (n ? "L" : "M") + t.f2(X(n)) + " " + t.f2(Y(passes(n, s[1]))); }
        out.push('<path d="' + d + '" fill="none" stroke-width="2.2" ' + ink("stroke", s[2]) + "/>");
        out.push('<circle cx="' + t.f2(X(v.faces)) + '" cy="' + t.f2(y) + '" r="4.5" ' + ink("fill", s[2]) + "/>");
        out.push(text("lab", X1 + 6, Y(passes(100, s[1])) + 4, vi ? ["khí", "nước", "dầu"][k] : s[0], "start", ink("fill", s[2])));
      });
      return out.join("");
    },
  };
})());
