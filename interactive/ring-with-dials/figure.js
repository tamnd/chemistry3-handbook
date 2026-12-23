/* P4, chapter 4: five constants of a ring are free, and the sixth is computed; see figure.yaml. The colours are those of the volume. */
chbFigure("ring-with-dials", (function () {

  var W = 460, H = 262, FORWARD = "#0F6868", BACK = "#BE123C", GREY = "#6B7280";
  var P = { A: [230, 52], B: [352, 208], C: [108, 208] };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, extra) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '"' + (extra || ' text-anchor="middle"') + ">" + s + "</text>"; }
  // a thick arrow from p to q, beside the straight line between them: w is its width, side says on which side it lies
  function stream(p, q, w, hex) {
    var dx = q[0] - p[0], dy = q[1] - p[1], l = Math.sqrt(dx * dx + dy * dy), ux = dx / l, uy = dy / l, nx = -uy, ny = ux, s = 3 + w / 2, cut = 38, head = 9 + w * 0.5;
    var a = [p[0] + ux * cut + nx * s, p[1] + uy * cut + ny * s], b = [q[0] - ux * (cut + head) + nx * s, q[1] - uy * (cut + head) + ny * s];
    function at(o, f, g) { return (o[0] + nx * f + ux * g).toFixed(1) + "," + (o[1] + ny * f + uy * g).toFixed(1); }
    return '<polygon fill-opacity="0.75" ' + ink("fill", hex) + ' points="' + [at(a, w / 2, 0), at(b, w / 2, 0), at(b, w / 2 + 3, 0), at(b, 0, head), at(b, -w / 2 - 3, 0), at(b, -w / 2, 0), at(a, -w / 2, 0)].join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.ab / v.ba, c = b * v.bc / v.cb, all = 1 + b + c, ac = c * v.ca;
      return { ac: ac, a: 100 / all, b: 100 * b / all, c: 100 * c / all, say: ac > 1 + 1e-9 ? "fast" : "ring" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", s = [m.a * v.ab / 100, m.b * v.bc / 100, m.c * v.ca / 100], big = Math.max(s[0], s[1], s[2]);
      function w(x) { return Math.max(1, 17 * x / Math.max(big, 0.05)); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [["A", "B", s[0]], ["B", "C", s[1]], ["C", "A", s[2]]].forEach(function (e) {
        out.push(stream(P[e[0]], P[e[1]], w(e[2]), FORWARD), stream(P[e[1]], P[e[0]], w(e[2]), BACK));
      });
      [["A", m.a], ["B", m.b], ["C", m.c]].forEach(function (e) {
        var p = P[e[0]], r = 7 + 17 * Math.sqrt(e[1] / 100);
        out.push('<circle class="bg" cx="' + p[0] + '" cy="' + p[1] + '" r="' + r.toFixed(1) + '" stroke-width="1.4" ' + 'stroke="' + GREY + '"/>');
        out.push(text(p[0], p[1] + 4, e[0]), text(p[0] + (e[0] === "B" ? 42 : e[0] === "C" ? -42 : 0), p[1] + (e[0] === "A" ? -31 : 4), t.num(e[1], 0) + " %"));
      });
      out.push(text(14, 26, vi ? "A sang C, tính ra:" : "A to C, computed:", ' text-anchor="start"'), text(14, 44, t.num(m.ac, 3) + " " + (vi ? "mỗi giây" : "per second"), ' text-anchor="start" ' + ink("fill", BACK)));
      return out.join("");
    },
  };
})());
