/* O2, chapter 9: benzene and hydrogen beside an imagined molecule with three double bonds. The reader changes the ruler. See figure.yaml. */
chbFigure("gap-with-another-ruler", (function () {

  var W = 460, H = 300, FLOOR = 262, UNIT = 0.6, BENZENE = 205.3, BROWN = "#B45309", RED = "#BE123C";
  // The measured heat, how many times it is taken, and the double bonds of the drawing.
  var RULERS = [{ heat: 118.6, times: 3, doubles: [1] }, { heat: 229.6, times: 1.5, doubles: [1, 3] }, { heat: 332.3, times: 1, doubles: null }];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function heat(r) { return Math.round(10 * r.heat * r.times) / 10; }
  function double(p, q, mid) {                                            // a bond with a second line on the side of mid
    var dx = q[0] - p[0], dy = q[1] - p[1], n = Math.hypot(dx, dy), u = [dx / n, dy / n], v = [-u[1], u[0]], s = (mid[0] - p[0]) * v[0] + (mid[1] - p[1]) * v[1] > 0 ? 4 : -4;
    return bar(p[0], p[1], q[0], q[1], "#111827", 1.8) +
      bar(p[0] + s * v[0] + 3.5 * u[0], p[1] + s * v[1] + 3.5 * u[1], q[0] + s * v[0] - 3.5 * u[0], q[1] + s * v[1] - 3.5 * u[1], "#111827", 1.8);
  }
  function ring(x, y, r, doubles) {
    var p = [0, 1, 2, 3, 4, 5].map(function (k) { return [x + r * Math.sin(Math.PI / 3 * k), y - r * Math.cos(Math.PI / 3 * k)]; });
    return p.map(function (q, k) {
      var s = p[(k + 1) % 6];
      return doubles.indexOf(k) >= 0 ? double(q, s, [x, y]) : bar(q[0], q[1], s[0], s[1], "#111827", 1.8);
    }).join("");
  }
  function chain(x, y) {
    var p = [0, 1, 2, 3, 4, 5].map(function (k) { return [x + 17 * (k - 2.5), y + (k % 2 ? -5 : 5)]; });
    return p.slice(0, 5).map(function (q, k) { return k % 2 ? bar(q[0], q[1], p[k + 1][0], p[k + 1][1], "#111827", 1.8) : double(q, p[k + 1], [x, y]); }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = heat(RULERS[Math.round(v.r) - 1]);
      return { heat: h, gap: Math.round(10 * (h - BENZENE)) / 10, say: ["one", "two", "three"][Math.round(v.r) - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = RULERS[Math.round(v.r) - 1], out = [], top = FLOOR - UNIT * m.heat, b = FLOOR - UNIT * BENZENE;
      function box(x, y, hex, more) { return '<rect x="' + x + '" y="' + t.f2(y) + '" width="76" height="' + t.f2(FLOOR - y) + '" ' + more + " " + ink("stroke", hex) + "/>"; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      RULERS.forEach(function (q) { out.push(line("grid", 178, FLOOR - UNIT * heat(q), 312, FLOOR - UNIT * heat(q), ' stroke-dasharray="3 3"')); });
      out.push(box(70, b, BROWN, 'stroke-width="1.6" fill="' + BROWN + '" fill-opacity="0.28"'), box(214, top, RED, 'stroke-width="1.8" stroke-dasharray="6 4" fill="none"'));
      out.push(line("axis", 44, FLOOR, 416, FLOOR));
      out.push(bar(148, b, 212, b, BROWN, 1, ' stroke-dasharray="2 3"'), bar(180, b - 3, 180, top + 3, RED, 1.8));
      [[b, -1], [top, 1]].forEach(function (e) { out.push(bar(180, e[0], 176, e[0] + 7 * e[1], RED, 1.8), bar(180, e[0], 184, e[0] + 7 * e[1], RED, 1.8)); });
      out.push(text("lab", 172, (b + top) / 2 + 4, t.num(m.gap, 1), "end"));
      out.push(text("lab", 108, b + 20, t.num(BENZENE, 1)), text("lab", 252, top + 20, t.num(m.heat, 1)));
      out.push(text("lab", 108, FLOOR + 18, "benzene"), text("lab", 252, FLOOR + 18, vi ? "tưởng tượng" : "imagined"));
      out.push(text("lab", 368, FLOOR + 18, vi ? "thước đo" : "the ruler"), text("lab", 368, 128, t.num(r.heat, 1) + (r.times === 1 ? "" : " × " + t.num(r.times, r.times === 3 ? 0 : 1))));
      out.push(ring(108, 226, 19, [0, 2, 4]), r.doubles ? ring(368, 190, 30, r.doubles) : chain(368, 190));
      return out.join("");
    },
  };
})());
