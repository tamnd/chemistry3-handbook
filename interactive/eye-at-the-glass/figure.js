/* F2, chapter 4: one surface, one eye, and the line on the scale where the eye finds it; see figure.yaml. The colours
   are those of the chapter (figs/F2/_f2_04.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("eye-at-the-glass", (function () {
  var W = 400, H = 236, PX = 2.7, MID = 118, CX = 292, WATER = "#3B78A8", PUSH = "#B3471B";

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function one(d) { return Math.PI * d * d / 4000; }            // mL in one millimetre
  function slip(up, d) {
    var a = Math.abs(up) * Math.PI / 180, r = d / 2;
    return up >= 0 ? r * Math.tan(a) : -r * Math.tan(Math.asin(Math.sin(a) / 1.33));
  }
  function text(c, x, y, s, anchor, style) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = slip(v.up, v.wide);
      return { slip: s, one: one(v.wide), wrong: s * one(v.wide), say: v.up > 0 ? "above" : v.up < 0 ? "below" : "level" };
    },
    draw: function (v, m, t) {
      var out = [], r = v.wide / 2, L = CX - r * PX, R = CX + r * PX, mm = 1 / m.one, i, k, y, p = [], big, col = v.up ? PUSH : WATER;
      function Y(h) { return MID - h * PX; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = -24; i <= 24; i++) {                              // the surface climbs 3 mm at the wall, as in the still picture
        k = i / 24 * r;
        p.push(t.f2(CX + k * PX) + "," + t.f2(Y(3.2 * (Math.cosh(k / 2.7) - 1) / (Math.cosh(r / 2.7) - 1))));
      }
      out.push('<polygon fill-opacity="0.28" style="' + ink("fill", WATER) + '" points="' + L + "," + (H - 8) + " " + p.join(" ") + " " + R + "," + (H - 8) + '"/>');
      out.push('<polyline fill="none" stroke-width="1.6" style="' + ink("stroke", WATER) + '" points="' + p.join(" ") + '"/>');
      out.push('<path class="glass" d="M' + t.f2(L) + " 8V" + (H - 8) + "M" + t.f2(R) + " 8V" + (H - 8) + '"/>');
      big = mm * PX * 5 < 24 ? 10 : mm * PX < 5 ? 5 : 1;         // which lines have a number
      for (i = -60; i <= 60; i++) {
        y = Y(i * mm);
        if (y < 12 || y > H - 12 || (mm * PX < 2.6 && i % 5)) continue;
        k = i % 10 === 0 ? 13 : i % 5 === 0 ? 10 : 6;
        out.push('<line class="tick" x1="' + t.f2(L) + '" y1="' + t.f2(y) + '" x2="' + t.f2(L + k) + '" y2="' + t.f2(y) + '"/>');
        if (i % big === 0) out.push(text("num", R + 6, y + 3.5, 100 + i, "start"));
      }
      var far = 43, a = v.up * Math.PI / 180, x0 = L - far * PX, y0 = Y(m.slip + far * Math.tan(a)), e = 13;
      out.push('<polyline fill="none" stroke-width="1.6" style="' + ink("stroke", col) + '" points="' + t.f2(x0 + e * Math.cos(a)) + "," + t.f2(y0 + e * Math.sin(a)) +
        " " + t.f2(L) + "," + t.f2(Y(m.slip)) + " " + CX + "," + MID + '"/>');
      out.push('<circle r="3.4" style="' + ink("fill", col) + '" cx="' + t.f2(L) + '" cy="' + t.f2(Y(m.slip)) + '"/>');
      out.push('<circle class="dot" r="2.8" cx="' + CX + '" cy="' + MID + '"/>');
      out.push('<g transform="translate(' + t.f2(x0) + " " + t.f2(y0) + ") rotate(" + v.up + ')"><path class="body" d="M' + -e + " 0Q0 -13 " + e + " 0Q0 13 " + -e +
        ' 0Z"/><circle class="fill-ink" cx="4" cy="0" r="4.6"/></g>');
      out.push(text("lab", L - 9, Y(m.slip) + (v.up > 0 ? 18 : -9), t.num(100 + m.wrong, 1) + " mL", "end", ink("fill", col)));
      return out.join("");
    },
  };
})());
