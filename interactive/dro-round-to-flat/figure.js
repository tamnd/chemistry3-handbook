/* P8, chapter 1: a drop of water on a table that it does not wet, from a ball to a puddle. See figure.yaml. */
chbFigure("dro-round-to-flat", (function () {
  var WATER = "#7DB8E8", EDGE = "#1D4ED8", GREY = "#6B7280", LC = 1000 * Math.sqrt(0.07197 / (997.05 * 9.80665)), S = 11, CX = 226, FLOOR = 170;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function line(x1, y1, x2, y2, hex, width, more) { return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  /* the edge of the drop from its top to the table, in capillary lengths; b is the bend at the top */
  function shape(b, ds, pts) {
    var r = 0, z = 0, p = 0, v = 0, w = 0, k, k1, r1, z1, p1, k2, r2, z2, p2, f;
    for (k = 0; k < 4000; k++) {
      k1 = r < 1e-9 ? b : 2 * b + z - Math.sin(p) / r;
      r1 = r + Math.cos(p) * ds / 2; z1 = z + Math.sin(p) * ds / 2; p1 = p + k1 * ds / 2;
      k2 = 2 * b + z1 - Math.sin(p1) / r1;
      r2 = r + Math.cos(p1) * ds; z2 = z + Math.sin(p1) * ds; p2 = p + k2 * ds;
      if (p2 >= Math.PI) { f = (Math.PI - p) / (p2 - p); r2 = r + f * (r2 - r); z2 = z + f * (z2 - z); }
      v += Math.PI * Math.pow((r + r2) / 2, 2) * (z2 - z); w = Math.max(w, r2);
      r = r2; z = z2;
      if (pts) pts.push([r, z]);
      if (p2 >= Math.PI) break;
      p = p2;
    }
    return { h: z, w: w, v: v };
  }
  function drop(d, pts) {
    var want = Math.PI / 6 * Math.pow(d / LC, 3), lo = -12, hi = 4, ds = d > 4 ? 0.01 : 0.002, m, k;
    for (k = 0; k < 50; k++) { m = (lo + hi) / 2; if (shape(Math.exp(m), ds).v > want) lo = m; else hi = m; }
    return shape(Math.exp(m), ds, pts);
  }
  return {
    view: "0 0 476 250",
    model: function (v) { var s = drop(v.d), q = Math.pow(v.d / 2 / LC, 2); return { h: s.h * LC, w: 2 * s.w * LC, q: q, say: q < 0.3 ? "round" : q > 3 ? "flat" : "between" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", pts = [[0, 0]], out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', all, top = FLOOR - m.h * S, half = m.w / 2 * S, limit = FLOOR - 2 * LC * S;
      drop(v.d, pts);
      all = pts.map(function (q) { return [CX + q[0] * LC * S, top + q[1] * LC * S]; });
      all = all.concat(all.slice().reverse().map(function (q) { return [2 * CX - q[0], q[1]]; }));
      out += '<rect x="20" y="' + FLOOR + '" width="436" height="9" fill="' + GREY + '" fill-opacity="0.35"/>' + line(20, FLOOR, 456, FLOOR, GREY, 1.2) + line(20, limit, 456, limit, GREY, 1.1, 'stroke-dasharray="5 4"') +
        '<polygon points="' + all.map(function (q) { return f1(q[0]) + "," + f1(q[1]); }).join(" ") + '" fill="' + WATER + '" fill-opacity="0.8" stroke-width="1.8" style="' + ink("stroke", EDGE) + '"/>' +
        text(20, limit - 7, vi ? "hai độ dài mao dẫn" : "two capillary lengths") +
        line(CX + half + 12, top, CX + half + 12, FLOOR, GREY, 1.2) + line(CX + half + 8, top, CX + half + 16, top, GREY, 1.2) + text(CX + half + 18, Math.min((top + FLOOR) / 2, FLOOR - 11) + 4, t.num(m.h, 1) + " mm") +
        line(CX - half, 192, CX + half, 192, GREY, 1.2) + line(CX - half, 188, CX - half, 196, GREY, 1.2) + line(CX + half, 188, CX + half, 196, GREY, 1.2) + text(CX, 209, t.num(m.w, 1) + " mm", 'text-anchor="middle"');
      out += line(400, 232, 455, 232, GREY, 1.6) + text(427.5, 225, "5 mm", 'text-anchor="middle"');
      return out + text(20, 20, vi ? "giọt nước nhìn từ bên cạnh, 25 °C" : "a drop of water from the side, 25 °C");
    }
  };
})());
