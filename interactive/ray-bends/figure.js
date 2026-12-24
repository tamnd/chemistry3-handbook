/* P1, chapter 4: the ray of a tube between two plates and two coils; see figure.yaml. The colours are those of the chapter
   (figs/P1/_p1_04.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("ray-bends", (function () {
  var W = 400, H = 190, NEG = "#2B6CB0", POS = "#B45309", GLOW = "#15803D", METAL = "#6B7280";
  var Y = 96, X0 = 130, X1 = 218, XE = 366;      // the middle line, the plates, the end of the tube
  var SCALE = 3, PER = (XE - (X0 + X1) / 2) / 110;   // the bend is drawn 3 times larger; pixels for each cm of shift

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function sign(x, y, plus) {
    var a = ink("stroke", plus ? POS : NEG) + ' stroke-width="1.6"';
    var s = '<line x1="' + (x - 4) + '" y1="' + y + '" x2="' + (x + 4) + '" y2="' + y + '" ' + a + "/>";
    return plus ? s + '<line x1="' + x + '" y1="' + (y - 4) + '" x2="' + x + '" y2="' + (y + 4) + '" ' + a + "/>" : s;
  }
  function bar(x, y, w, h) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="1.5" fill-opacity=".35" stroke-width="1" ' +
      'stroke="currentColor" fill="' + METAL + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var shift = 8 * (v.u / 225 + v.b / 5.5), field = Math.abs(v.u) / 1.5;
      if (Math.abs(shift) < 1e-9) shift = 0;
      var speed = v.b > 0 ? field * 100 / (v.b * 1e-4) / 1e6 : 0;
      var say = v.u === 0 && v.b === 0 ? "rest" : Math.abs(shift) < 0.1 ? "even" : shift < 0 ? "down" : "up";
      return { shift: shift, size: Math.abs(shift), field: field, speed: speed, say: say };
    },
    draw: function (v, m, t) {
      var out = [], i, k = m.shift * SCALE * PER / ((XE - (X0 + X1) / 2)), pts = [[34, Y], [X0, Y]], x, r = 74;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the glass
      out.push('<path fill="' + METAL + '" fill-opacity=".08" stroke="' + METAL + '" stroke-width="1.4" d="M18 ' + (Y - 26) + " H70 L104 " +
        (Y - 38) + " H232 L304 " + (Y - r) + " A 74 74 0 0 1 304 " + (Y + r) + " L232 " + (Y + 38) + " H104 L70 " + (Y + 26) + ' H18 Z"/>');
      out.push('<line class="ref" x1="' + X1 + '" y1="' + Y + '" x2="378" y2="' + Y + '"/>');
      out.push(bar(27, Y - 16, 7, 32) + bar(82, Y - 26, 11, 22) + bar(82, Y + 4, 11, 22));
      if (v.b > 0) out.push('<circle cx="' + (X0 + X1) / 2 + '" cy="' + Y + '" r="46" fill="none" stroke-dasharray="4 3" stroke-width="' +
        t.f2(0.8 + v.b / 4) + '" stroke="' + METAL + '"/>');
      out.push(bar(X0, Y - 34, X1 - X0, 11) + bar(X0, Y + 23, X1 - X0, 11));
      if (v.u !== 0) for (i = 0; i < 5; i++) {
        x = X0 + (X1 - X0) * (i + 0.5) / 5;
        out.push(sign(x, Y - 28.5, v.u > 0) + sign(x, Y + 28.5, v.u < 0));
      }
      // the ray: a parabola between the plates, then a straight line that seems to come from the middle of the plates
      for (i = 1; i <= 16; i++) {
        x = i / 16;
        pts.push([X0 + (X1 - X0) * x, Y - k * (X1 - X0) * x * x / 2]);
      }
      // where the straight line meets the round end: a circle of radius 74 about (304, Y)
      var mid = (X0 + X1) / 2, A = 1 + k * k, B = -2 * 304 - 2 * k * k * mid, C = 304 * 304 + k * k * mid * mid - r * r;
      x = (-B + Math.sqrt(B * B - 4 * A * C)) / (2 * A);
      pts.push([x, Y - k * (x - mid)]);
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", NEG) + ' points="' +
        pts.map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") + '"/>');
      out.push('<circle r="4.5" ' + ink("fill", GLOW) + ' cx="' + t.f2(x) + '" cy="' + t.f2(Y - k * (x - mid)) + '"/>');
      var vi = t.lang === "vi";
      out.push(text("lab", 30, Y + 44, vi ? "cathode" : "cathode"));
      if (v.b > 0) out.push(text("lab", mid, Y + 62, vi ? "cuộn dây" : "coils"));
      return out.join("");
    },
  };
})());
