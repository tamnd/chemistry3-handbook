/* M3, chapter 11: two round grains that join, with atoms from the surface or from the border. See figure.yaml. */
chbFigure("rte-two-grains-one-neck", (function () {
  var W = 440, H = 270, R = 84, X = 220, Y = 122, LINE = "#374151", SOLID = "#F3DBBB", RIM = "#B45309", PULL = "#1D4ED8";
  function shorter(v) { return v.way ? v.neck * v.neck / 4 : 0; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shorter(v);
      return { half: 100 * v.neck, shorter: 100 * s, density: 60 / Math.pow(1 - s, 3), say: v.neck === 0 ? "touch" : v.way ? "border" : "surface" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], d = R * (1 - shorter(v)), n = R * v.neck, f = n > 0 ? (d * d + n * n - R * R) / (2 * (R - n)) : 0, k, s, a, c, u, w;
      function p(x, y) { return t.f2(x) + " " + t.f2(y); }
      function tip(x0, y0, x1, y1) {                      // an arrow
        var l = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0)), e = (x1 - x0) / l, g = (y1 - y0) / l;
        out.push('<path d="M' + p(x0, y0) + "L" + p(x1 - 6 * e, y1 - 6 * g) + '" stroke="' + PULL + '" stroke-width="2.4"/><path d="M' + p(x1, y1) + "L" + p(x1 - 9 * e - 5 * g, y1 - 9 * g + 5 * e) + "L" + p(x1 - 9 * e + 5 * g, y1 - 9 * g - 5 * e) + 'Z" fill="' + PULL + '"/>');
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      if (f > 0.4) {                                      // the hollow of the neck is a circle that touches both grains
        a = Math.atan2(n + f, d);
        c = R * Math.cos(a);
        s = R * Math.sin(a);
        out.push('<path d="M' + p(X + d - c, Y - s) + "A" + R + " " + R + " 0 1 1 " + p(X + d - c, Y + s) + "A" + t.f2(f) + " " + t.f2(f) + " 0 0 0 " + p(X - d + c, Y + s) + "A" + R + " " + R + " 0 1 1 " + p(X - d + c, Y - s) + "A" + t.f2(f) + " " + t.f2(f) + ' 0 0 0 ' + p(X + d - c, Y - s) + 'Z" fill="' + SOLID + '" stroke="' + RIM + '" stroke-width="2"/>');
      } else {
        for (k = -1; k < 2; k += 2) out.push('<circle cx="' + t.f2(X + k * d) + '" cy="' + Y + '" r="' + R + '" fill="' + SOLID + '" stroke="' + RIM + '" stroke-width="2"/>');
      }
      if (n > 0) out.push('<path d="M' + p(X, Y - n) + "L" + p(X, Y + n) + '" stroke="' + LINE + '" stroke-width="2"/>');
      for (k = -1; k < 2; k += 2) {
        out.push('<path d="M' + p(X + k * R, Y - 96) + "L" + p(X + k * R, Y + 122) + '" stroke="#94A3B8" stroke-width="1.4" stroke-dasharray="5 4"/>');
        out.push('<circle cx="' + t.f2(X + k * d) + '" cy="' + Y + '" r="4" fill="' + LINE + '"/>');
        out.push('<path d="M' + p(X + k * d, Y) + "L" + p(X + k * d, Y + 108) + '" stroke="' + LINE + '" stroke-width="1.2"/>');
        if (n > 0 && v.way) tip(X, Y + k * 4, X, Y + k * Math.max(14, n - 2));
        if (n > 0 && !v.way) for (u = -1; u < 2; u += 2) { w = Math.atan2(n + f, d); tip(X + u * (d - (R + 10) * Math.cos(w + 0.45)), Y + k * (R + 10) * Math.sin(w + 0.45), X + u * (d - (R + 10) * Math.cos(w + 0.08)), Y + k * (R + 10) * Math.sin(w + 0.08)); }
      }
      out.push('<path d="M' + p(X - d, Y + 104) + "L" + p(X + d, Y + 104) + '" stroke="' + LINE + '" stroke-width="1.6"/>');
      out.push('<text class="lab" x="' + X + '" y="' + (Y + 96) + '" text-anchor="middle">' + (vi ? "khoảng cách hai tâm" : "from middle to middle") + "</text>");
      out.push('<text class="num" x="' + X + '" y="262" text-anchor="middle">' + (vi ? "nét đứt: hai tâm lúc đầu" : "dashed: the middles at the start") + "</text>");
      return out.join("");
    },
  };
})());
