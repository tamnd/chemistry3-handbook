/* M3, Chapter 7: a weight on two springs between two plates, in a frame that you tilt; see figure.yaml. u goes along the axis to plate 1, v across it. */
chbFigure("mass-between-plates", (function () {
  var G = 9.81, F0 = 3000, D = 2000, AREA = 0.2e-6, EPS = 8.854e-12, PX = 60 / D, CX = 185, CY = 148;       // PX: px for one nm of the distance
  function far(d) { return EPS * AREA / (d * 1e-9) * 1e15; }                                                 // in fF
  return {
    view: "0 0 440 320",
    model: function (v) {
      var x = G * Math.sin(v.tilt * Math.PI / 180) / Math.pow(2 * Math.PI * F0, 2) * 1e9, a = Math.abs(v.tilt);
      return { shift: x, one: D - x, two: D + x, diff: far(D - x) - far(D + x), say: v.tilt === 0 ? "level" : v.tilt === 90 ? "upright" : v.tilt === -90 ? "over" : a >= 70 ? "steep" : "tilted" };
    },
    draw: function (v, m, t) {
      var w = v.tilt * Math.PI / 180, c = Math.cos(w), s = Math.sin(w), out = "", x = 20 * m.shift * PX, k, sg, p, vi = t.lang === "vi";
      function at(u, q) { return [CX + u * c - q * s, CY + u * s + q * c]; }
      function xy(u, q) { var r = at(u, q); return t.f2(r[0]) + "," + t.f2(r[1]); }
      function box(u0, u1, q0, q1, fill, wide) {
        return '<polygon points="' + [xy(u0, q0), xy(u1, q0), xy(u1, q1), xy(u0, q1)].join(" ") + '" fill="' + fill + '" stroke="#374151" stroke-width="' + wide + '"/>';
      }
      for (sg = 1; sg > -2; sg -= 2) {
        out += box(sg * 87, sg * 98, -56, 56, "#9CA3AF", 1.2);
        out += box(-24, 24, sg * 118 - 2, sg * 118 + 2, "#374151", 1);
        p = [xy(x, sg * 44), xy(x, sg * 52)];
        for (k = 0; k < 8; k++) p.push(xy(x * (1 - (k + 0.5) / 8) + (k % 2 ? 8 : -8), sg * (52 + 58 * (k + 0.5) / 8)));
        p.push(xy(0, sg * 110), xy(0, sg * 117));
        out += '<polyline points="' + p.join(" ") + '" fill="none" stroke="#374151" stroke-width="1.8" stroke-linejoin="round"/>';
        p = at(sg * 112, 0);
        out += '<text class="lab" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) + '" text-anchor="middle">' + (sg > 0 ? "1" : "2") + "</text>";
      }
      out += box(-27, 27, -44, 44, "none", 1).replace("/>", ' stroke-dasharray="4 3"/>');
      out += box(x - 27, x + 27, -44, 44, "#B9C8F2", 1.8);
      out += '<line x1="380" y1="90" x2="380" y2="185" stroke="#B91C1C" stroke-width="4"/><polygon points="371,183 389,183 380,203" fill="#B91C1C"/>';
      out += '<text class="lab" x="380" y="78" text-anchor="middle">' + (vi ? "lực hút" : "pull") + "</text>";
      out += '<text class="lab" x="430" y="312" text-anchor="end">' + (vi ? "độ dịch vẽ lớn gấp 20 lần" : "shift drawn 20 times too large") + "</text>";
      return '<rect class="bg" x="0" y="0" width="440" height="320"/>' + out;
    },
  };
})());
