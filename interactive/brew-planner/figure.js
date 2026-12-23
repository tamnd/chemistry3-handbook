/* E1, chapter 5: the strength of a pot of coffee against the water for one gram of powder; see figure.yaml. The still picture is
   figs/E1/e1-05-brew-planner.py. */
chbFigure("brew-planner", (function () {
  var W = 400, H = 230, Y = 0.207, X0 = 40, X1 = 250, Y0 = 190, TOP = 160, RMAX = 30, SMAX = 6, HARD = "#7C3F16", DOT = "#0F6868", COFFEE = "#5B3A1E";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function px(r) { return X0 + ((X1 - X0) * r) / RMAX; }
  function py(s) { return Y0 - (TOP * s) / SMAX; }
  function at(r) { return (100 * Y) / (r + Y); }
  function path(a, b, t) {
    var d = "", k, r;
    for (k = 0; k <= 40; k++) { r = a + ((b - a) * k) / 40; d += (k ? "L" : "M") + t.f2(px(r)) + " " + t.f2(py(at(r))); }
    return d;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var solved = v.g * Y, ratio = v.w / v.g;
      return { solved: solved, ratio: ratio, strength: (100 * solved) / (v.w + solved), say: ratio >= 5 - 1e-9 && ratio <= 25 + 1e-9 ? "inside" : "outside" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, x, y, h = 30 + (90 * v.w) / 1000, off = m.ratio > RMAX, dark = Math.min(0.95, 0.12 + m.strength / 3);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k <= 6; k += 2) out.push('<text class="num" x="' + (X0 - 6) + '" y="' + t.f2(py(k) + 4) + '" text-anchor="end">' + k + "</text>");
      for (k = 5; k <= 30; k += 5) out.push('<text class="num" x="' + t.f2(px(k)) + '" y="' + (Y0 + 14) + '" text-anchor="middle">' + k + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y0 - TOP) + '"/>');
      out.push('<text class="num" x="' + X0 + '" y="18">' + (vi ? "độ đậm (%)" : "strength (%)") + '</text><text class="num" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 31) + '" text-anchor="middle">' +
        (vi ? "gam nước cho 1 g cà phê" : "grams of water for 1 g of coffee") + "</text>");
      out.push('<path d="' + path(5, 25, t) + '" fill="none" stroke-width="2.6" ' + ink("stroke", HARD) + "/>");
      out.push('<path d="' + path(3.3, 5, t) + path(25, 30, t) + '" fill="none" stroke-width="1.8" stroke-dasharray="4 4" ' + ink("stroke", HARD) + "/>");
      x = off ? X1 : px(m.ratio); y = py(m.strength);
      if (off) out.push('<path d="M' + X1 + " " + t.f2(y - 7) + "l10 7l-10 7z" + '" ' + ink("fill", DOT) + "/>");
      else out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" ' + ink("fill", DOT) + "/>");
      out.push('<rect x="290" y="' + t.f2(Y0 - h) + '" width="80" height="' + t.f2(h) + '" fill="' + COFFEE + '" fill-opacity="' + t.f2(dark) + '"/>');
      out.push('<path d="M284 ' + (Y0 - 135) + "L290 " + Y0 + "H370L376 " + (Y0 - 135) + '" fill="none" class="axis"/>');
      out.push('<text class="lab" x="330" y="' + (Y0 - 143) + '" text-anchor="middle">' + t.num(m.strength, 2) + " %</text>");
      return out.join("");
    },
  };
})());
