/* A2, chapter 5: two atoms on a spring and their note on the axis; see figure.yaml. */
chbFigure("spring-slider", (function () {
  var W = 460, H = 210, PURPLE = "#86198F", MASS = { H: 1.008, D: 2.014, C: 12, N: 14.003, O: 15.995 }, R = { H: 11, D: 13, C: 19, N: 19, O: 20 };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  var FILL = { H: "#FFFFFF", D: "#FFFFFF", C: "#4B5563", N: "#1D4ED8", O: "#BE123C" };
  function ball(x, y, r, who) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + FILL[who] + '" stroke="#1F2328" stroke-width="1"/>' +
      '<text x="' + x.toFixed(1) + '" y="' + (y + 4.5).toFixed(1) + '" text-anchor="middle" style="font-size:13px" fill="' + (who === "H" || who === "D" ? "#1F2328" : "#FFFFFF") + '">' + who + "</text>";
  }
  function who(v) { return ["CNO".charAt(Math.round(v.left) - 1), "HDCNO".charAt(Math.round(v.right) - 1)]; }
  function X(n) { return 30 + (4000 - Math.max(600, Math.min(4000, n))) / 3400 * 400; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = who(v), a = MASS[w[0]], b = MASS[w[1]], m = a * b / (a + b), n = 130.28 * Math.sqrt(v.k / m);
      return { mass: m, note: n, say: n >= 2500 ? "left" : n >= 1900 ? "triple" : n >= 1650 ? "middle" : n >= 1500 ? "between" : "forest" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", w = who(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = 130 + R[w[0]], b = 330 - R[w[1]], n = 18, i, d = "M" + a + " 55", x;
      for (i = 0; i < n; i++) d += "L" + t.f2(a + 8 + (i + 0.5) * (b - a - 16) / n) + " " + (i % 2 ? 64 : 46);
      out += '<path fill="none" ' + ink("stroke", PURPLE) + ' stroke-width="' + t.f2(v.k / 420) + '" d="' + d + "L" + b + ' 55"/>';
      out += ball(130, 55, R[w[0]], w[0]) + ball(330, 55, R[w[1]], w[1]) + text("num", 230, 28, v.k + " N/m");
      [[4000, 2500], [2300, 2000], [1820, 1650], [1500, 600]].forEach(function (z) {
        out += '<rect fill-opacity="0.16" ' + ink("fill", z[0] === 1820 ? PURPLE : "#6B7280") + ' x="' + t.f2(X(z[0])) + '" y="128" width="' + t.f2(X(z[1]) - X(z[0])) + '" height="32"/>';
      });
      out += line("axis", 30, 160, 430, 160);
      for (i = 4000; i >= 1000; i -= 1000) out += line("axis", X(i), 160, X(i), 165) + text("num", X(i), 178, i);
      x = X(m.note);
      out += line("", x, 122, x, 160, ' stroke-width="2.6" ' + ink("stroke", PURPLE)) + text("num", x, 116, m.note.toFixed(0) + (m.note > 4000 ? (vi ? ", ngoài trục" : ", off the axis") : ""), x < 80 ? "start" : x > 400 ? "end" : "middle");
      return out + text("num", 230, 200, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹");
    },
  };
})());
