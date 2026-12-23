/* Q1, chapter 2: the levels of a box with hard walls when one wall is pulled; see figure.yaml. */
chbFigure("length-of-the-box", (function () {
  var W = 460, H = 250, X0 = 66, NM = 178, Y0 = 210, EV = 28, UNIT = 0.376030;        // UNIT: h^2/(8 m) in eV nm^2
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = UNIT / (v.length * v.length), m = { lowest: e, jump: 3 * e, light: 1239.842 / (3 * e) };
      m.say = m.light < 380 ? "ultraviolet" : m.light <= 750 ? "visible" : "infrared";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, j, y, x2 = X0 + NM * v.length, xa = X0 + NM * v.length / 2;
      function py(e) { return Y0 - EV * e; }
      for (i = 0; i <= 6; i += 2) out += line("tick", 40, py(i), 46, py(i)) + text("num", 34, py(i) + 4, String(i), "end");
      out += line("axis", 46, Y0, 46, 24) + text("num", 8, 16, vi ? "năng lượng, eV" : "energy, eV", "start");
      out += line("axis", X0, Y0, x2, Y0) + line("axis", X0, Y0, X0, 24, ' stroke-width="3"') + line("axis", x2, Y0, x2, 24, ' stroke-width="3"');
      for (j = 1; j * j * m.lowest <= 6.4; j++) {
        y = py(j * j * m.lowest);
        out += line("", X0, y, x2, y, ' stroke-width="2.4" ' + ink("stroke", "#1D4ED8"));
        if (j < 2 || j * j * m.lowest - (j - 1) * (j - 1) * m.lowest > 0.45) out += text("num", x2 + 8, y + 4, String(j), "start");
      }
      out += line("", xa, py(m.lowest), xa, py(4 * m.lowest) + 7, ' stroke-width="1.8" ' + ink("stroke", "#B45309"));
      y = py(4 * m.lowest);
      out += '<path ' + ink("fill", "#B45309") + ' d="M' + t.f2(xa) + " " + t.f2(y + 1) + "l-4.5 9h9z" + '"/>';
      return out + text("num", (X0 + x2) / 2, Y0 + 20, t.num(v.length, 2) + " nm");
    },
  };
})());
