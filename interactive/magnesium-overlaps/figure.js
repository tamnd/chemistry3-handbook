/* M2, chapter 8: an s band and a p band that open as the atoms come closer, and the two bands as ladders at the chosen distance.
   See figure.yaml. */
chbFigure("magnesium-overlaps", (function () {

  var W = 460, H = 268, FULL = "#111827", BAND = "#6D28D9", RED = "#BE123C", ATOM = "#4B5563", X0 = 34, X1 = 254, Y0 = 232, UN = 14.4, LOW = -5;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function grow(d) { return Math.exp(-(d - 320) / 90); }
  function px(d) { return X0 + (X1 - X0) * (d - 280) / 420; }
  function py(e) { return Y0 - UN * (e - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = 2.7 - 5.4 * grow(v.d);
      return { space: g, say: g > 0 ? "gap" : "overlap" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, d, bands, w = grow(v.d), water;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      bands = [[0, 2.2, FULL], [2.7, 3.2, BAND]];
      bands.forEach(function (b) {
        var up = [], down = [];
        for (i = 0; i <= 80; i++) { d = 280 + 420 * i / 80; up.push(t.f2(px(d)) + "," + t.f2(py(Math.min(9.6, b[0] + b[1] * grow(d))))); down.push(t.f2(px(d)) + "," + t.f2(py(Math.max(LOW, b[0] - b[1] * grow(d))))); }
        out.push('<polygon fill="' + b[2] + '" fill-opacity="0.2" points="' + up.concat(down.slice().reverse()).join(" ") + '"/>');
        out.push('<polyline fill="none" stroke-width="1.6" ' + ink("stroke", b[2]) + ' points="' + up.join(" ") + '"/>');
        out.push('<polyline fill="none" stroke-width="1.6" ' + ink("stroke", b[2]) + ' points="' + down.join(" ") + '"/>');
      });
      out.push(line("axis", X0, Y0, X1 + 8, Y0), line("axis", X0, Y0, X0, 20));
      [300, 400, 500, 600, 700].forEach(function (p) { out.push(line("axis", px(p), Y0, px(p), Y0 + 4), text("num", px(p), Y0 + 16, String(p))); });
      out.push(text("lab", (X0 + X1) / 2, Y0 + 32, vi ? "khoảng cách, pm" : "distance in pm"), text("lab", X0 - 26, 14, vi ? "năng lượng" : "energy", "start"));
      out.push(line("", px(v.d), Y0, px(v.d), 22, ' stroke-width="1.6" stroke-dasharray="4 3" ' + ink("stroke", RED)));
      /* the two ladders: 12 rungs each. As many rungs are free in the s band as are filled in the p band, so the water line lies at 2.7 * 2.2 / 5.4 eV. */
      water = m.space > 0 ? 99 : 2.7 * 2.2 / 5.4;
      for (i = 0; i < 12; i++) {
        d = -2.2 * w + 4.4 * w * (i + 0.5) / 12;
        out.push(line("", 292, py(d), 342, py(d), ' stroke-width="' + (d < water ? 2.6 : 0.8) + '" ' + ink("stroke", d < water ? FULL : ATOM)));
        d = 2.7 - 3.2 * w + 6.4 * w * (i + 0.5) / 12;
        if (d < 9.6) out.push(line("", 362, py(d), 412, py(d), ' stroke-width="' + (m.space < 0 && d < water ? 2.6 : 0.8) + '" ' + ink("stroke", m.space < 0 && d < water ? FULL : BAND)));
      }
      out.push(text("lab", 317, Y0 + 16, vi ? "vùng s" : "s band"), text("lab", 387, Y0 + 16, vi ? "vùng p" : "p band"));
      return out.join("");
    },
  };
})());
