/* M3, chapter 2: crystals grow from many starts until they touch, seen in a flat square with an edge of 1 mm. See figure.yaml. */
chbFigure("spo-many-starts", (function () {
  var W = 440, H = 300, S = 250, X = 14, Y = 34, LINE = "#374151", LIQUID = "#FBE3CF";
  var SHADES = ["#D7DBE0", "#C3C9D1", "#E6E8EB", "#B3BAC4", "#CDD2D9", "#DEE1E5", "#BBC2CB"];

  function seed(i) {
    return [0.02 + 0.96 * ((0.31 + 0.7548776662466927 * (i + 1) + 0.03 * Math.sin(7 * i)) % 1), 0.02 + 0.96 * ((0.17 + 0.5698402909980532 * (i + 1) + 0.03 * Math.cos(5 * i)) % 1)];
  }
  function clip(poly, a, b, c) {                          // the part with a x + b y <= c
    var out = [], i, p, q, u, v, w;
    for (i = 0; i < poly.length; i++) {
      p = poly[i];
      q = poly[(i + 1) % poly.length];
      u = a * p[0] + b * p[1] - c;
      v = a * q[0] + b * q[1] - c;
      if (u <= 0) out.push(p);
      if (u * v < 0) { w = u / (u - v); out.push([p[0] + w * (q[0] - p[0]), p[1] + w * (q[1] - p[1])]); }
    }
    return out;
  }
  function area(p) {
    var s = 0, i, q;
    for (i = 0; i < p.length; i++) { q = p[(i + 1) % p.length]; s += p[i][0] * q[1] - q[0] * p[i][1]; }
    return Math.abs(s) / 2;
  }
  function crystals(n, r) {                               // each crystal is a ball cut where its neighbours arrive at the same time
    var s = [], out = [], i, j, p, a, b;
    for (i = 0; i < n; i++) s.push(seed(i));
    for (i = 0; i < n; i++) {
      p = [[0, 0], [1, 0], [1, 1], [0, 1]];
      a = s[i];
      for (j = 0; j < n; j++) {
        b = s[j];
        if (j !== i) p = clip(p, b[0] - a[0], b[1] - a[1], (b[0] * b[0] + b[1] * b[1] - a[0] * a[0] - a[1] * a[1]) / 2);
      }
      for (j = 0; j < 48; j++) p = clip(p, Math.cos(Math.PI * j / 24), Math.sin(Math.PI * j / 24), r + a[0] * Math.cos(Math.PI * j / 24) + a[1] * Math.sin(Math.PI * j / 24));
      out.push(p);
    }
    return out;
  }
  function rows(p, angle, gap) {                          // the rows of atoms of one crystal as thin lines
    var c = Math.cos(angle), s = Math.sin(angle), h = p.map(function (q) { return q[1] * c - q[0] * s; }), out = [], k, i, u, v, hit, q, w;
    for (k = Math.ceil(Math.min.apply(null, h) / gap); k <= Math.max.apply(null, h) / gap; k++) {
      hit = [];
      for (i = 0; i < p.length; i++) {
        q = p[(i + 1) % p.length];
        u = h[i] - k * gap;
        v = h[(i + 1) % p.length] - k * gap;
        if ((u <= 0) !== (v <= 0)) { w = u / (u - v); hit.push([p[i][0] + w * (q[0] - p[i][0]), p[i][1] + w * (q[1] - p[i][1])]); }
      }
      if (hit.length === 2) out.push(hit);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var full = 0;
      crystals(v.starts, 0.03 * v.time).forEach(function (p) { if (p.length > 2) full += area(p); });
      full *= 100;
      return { solid: full, width: 1000 / Math.sqrt(v.starts), say: full < 35 ? "apart" : full < 99.95 ? "touch" : "solid" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], x0 = X + S + 22;
      function px(q) { return t.f2(X + S * q[0]) + " " + t.f2(Y + S * (1 - q[1])); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X + '" y="' + Y + '" width="' + S + '" height="' + S + '" fill="' + LIQUID + '" stroke="' + LINE + '" stroke-width="1.6"/>');
      crystals(v.starts, 0.03 * v.time).forEach(function (p, i) {
        if (p.length < 3) return;
        var lines = rows(p, (i * 1.9416) % Math.PI, 0.026).map(function (h) { return "M" + px(h[0]) + "L" + px(h[1]); }).join("");
        out.push('<path d="M' + p.map(px).join("L") + 'Z" fill="' + SHADES[i % 7] + '" stroke="' + LINE + '" stroke-width="1.4" stroke-linejoin="round"/>');
        if (lines) out.push('<path d="' + lines + '" fill="none" stroke="#6B7280" stroke-width="0.6"/>');
      });
      out.push('<text class="lab" x="' + (X + S / 2) + '" y="22" text-anchor="middle">' + (vi ? "hình vuông cạnh 1 mm" : "a square of 1 mm") + "</text>");
      out.push('<text class="lab" x="' + x0 + '" y="60" text-anchor="start">' + (vi ? "số mầm: " : "starts: ") + v.starts + "</text>");
      out.push('<rect x="' + x0 + '" y="86" width="16" height="16" fill="' + LIQUID + '" stroke="' + LINE + '"/>');
      out.push('<text class="num" x="' + (x0 + 24) + '" y="99" text-anchor="start">' + (vi ? "chất lỏng" : "liquid") + "</text>");
      out.push('<rect x="' + x0 + '" y="112" width="16" height="16" fill="' + SHADES[0] + '" stroke="' + LINE + '"/>');
      out.push('<text class="num" x="' + (x0 + 24) + '" y="125" text-anchor="start">' + (vi ? "tinh thể" : "crystal") + "</text>");
      out.push('<text class="num" x="' + x0 + '" y="158" text-anchor="start">' + (vi ? "vạch mảnh: hướng" : "thin lines: direction") + "</text>");
      out.push('<text class="num" x="' + x0 + '" y="174" text-anchor="start">' + (vi ? "của các hàng nguyên tử" : "of the rows of atoms") + "</text>");
      return out.join("");
    },
  };
})());
