/* O1, chapter 12: five molecules with the price of each bond. The reader sets an energy, and every bond that costs no more than that
   lights up. The prices are those of Blanksby and Ellison (2003), Tables 1 and 2, in kJ/mol. The still twin is
   figs/O1/o1-12-weakest-bond-finder.py. */
chbFigure("weakest-bond-finder", (function () {
  var W = 420, H = 240, U = 46, HOT = "#B3261E", R = Math.PI / 180;
  /* c: the carbon atoms (y goes up). b: the bonds between them, [from, to, price, order]; price 0 stands for a bond without a number.
     h: the hydrogen atoms, [carbon, angle, price]. */
  var hex = [30, 90, 150, 210, 270, 330].map(function (a) { return [0.87 + Math.cos(a * R), 0.1 + Math.sin(a * R)]; });
  var M = [
    { name: "ethane", c: [[-0.6, 0], [0.6, 0]], b: [[0, 1, 377, 1]],
      h: [[0, 90, 423], [0, 180, 423], [0, 270, 423], [1, 90, 423], [1, 0, 423], [1, 270, 423]] },
    { name: "propane", c: [[-1.1, -0.2], [0, 0.4], [1.1, -0.2]], b: [[0, 1, 372, 1], [1, 2, 372, 1]],
      h: [[0, 118, 423], [0, 208, 423], [0, 298, 423], [1, 60, 413], [1, 120, 413], [2, 62, 423], [2, 332, 423], [2, 242, 423]] },
    { name: "2-methylpropane", c: [[-1.1, -0.3], [0, 0.3], [1.1, -0.3], [0, 1.45]], b: [[0, 1, 371, 1], [1, 2, 371, 1], [1, 3, 371, 1]],
      h: [[0, 118, 423], [0, 208, 423], [0, 298, 423], [1, 270, 404], [2, 62, 423], [2, 332, 423], [2, 242, 423], [3, 0, 423], [3, 90, 423], [3, 180, 423]] },
    { name: "propene", c: [[-1.1, -0.2], [0, 0.4], [1.1, -0.2]], b: [[0, 1, 424, 1], [1, 2, 0, 2]],
      h: [[0, 118, 372], [0, 208, 372], [0, 298, 372], [1, 90, 463], [2, 30, 463], [2, 270, 463]] },
    { name: "toluene", c: hex.concat([[-1.15, -0.95]]),
      b: [[0, 1, 0, 2], [1, 2, 0, 1], [2, 3, 0, 2], [3, 4, 0, 1], [4, 5, 0, 2], [5, 0, 0, 1], [3, 6, 433, 1]],
      h: [[0, 30, 472], [1, 90, 472], [2, 150, 472], [4, 270, 472], [5, 330, 472], [6, 120, 376], [6, 210, 376], [6, 300, 376]] }
  ];
  function prices(m) {
    return m.b.filter(function (b) { return b[2]; }).map(function (b) { return ["cc", b[2]]; }).concat(m.h.map(function (h) { return ["ch", h[2]]; }));
  }
  function ink(kind, hexa) { return kind + '="' + hexa + '" style="' + kind + ":color-mix(in srgb, " + hexa + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = prices(M[v.pick - 1]), low = Math.min.apply(null, all.map(function (p) { return p[1]; }));
      var open = all.filter(function (p) { return p[1] <= v.energy; });
      var kinds = open.map(function (p) { return p[0]; });
      return { weakest: low, open: open.length,
        say: !open.length ? "none" : kinds.indexOf("ch") < 0 ? "chain" : kinds.indexOf("cc") < 0 ? "hydrogen" : v.pick > 3 ? "strong" : "both" };
    },
    draw: function (v, m, t) {
      var one = M[v.pick - 1], xs = one.c.map(function (p) { return p[0]; }), ys = one.c.map(function (p) { return p[1]; });
      var mx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2, my = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', seen = {};
      function at(p) { return [W / 2 + U * (p[0] - mx), 108 - U * (p[1] - my)]; }
      function line(p, q, hot) {
        return '<line stroke-linecap="round" ' + (hot ? ink("stroke", HOT) + ' stroke-width="4"' : 'stroke="currentColor" stroke-width="1.7"') +
          ' x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>';
      }
      function text(x, y, s, extra) { return '<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (extra || "") + ">" + s + "</text>"; }
      one.b.forEach(function (b) {
        var p = at(one.c[b[0]]), q = at(one.c[b[1]]), n = Math.hypot(q[0] - p[0], q[1] - p[1]), nx = -(q[1] - p[1]) / n, ny = (q[0] - p[0]) / n;
        out += line(p, q, b[2] && b[2] <= v.energy);
        if (b[3] === 2) {
          var ring = one.c.length === 7, cx = at([0.87, 0.1]), side = ring ? ((cx[0] - p[0]) * nx + (cx[1] - p[1]) * ny > 0 ? 1 : -1) : 1;
          out += line([p[0] + side * nx * 6 + (q[0] - p[0]) * 0.13, p[1] + side * ny * 6 + (q[1] - p[1]) * 0.13],
            [q[0] + side * nx * 6 - (q[0] - p[0]) * 0.13, q[1] + side * ny * 6 - (q[1] - p[1]) * 0.13], false);
        }
      });
      one.h.forEach(function (h) {
        var p = at(one.c[h[0]]), dx = Math.cos(h[1] * R), dy = -Math.sin(h[1] * R), hot = h[2] <= v.energy;
        out += line(p, [p[0] + 23 * dx, p[1] + 23 * dy], hot) + text(p[0] + 32 * dx, p[1] + 32 * dy + 4, "H", hot ? ink("fill", HOT) : "");
      });
      /* a scale with the prices of this molecule */
      function x(e) { return 30 + (e - 360) * 360 / 120; }
      out += '<path class="axis" d="M30 214H390"/>';
      prices(one).forEach(function (p) {
        if (seen[p[1]]) return;
        seen[p[1]] = 1;
        var hot = p[1] <= v.energy;
        out += '<path class="axis" d="M' + t.f2(x(p[1])) + ' 209V219"/>' + text(x(p[1]), 233, p[1], hot ? ink("fill", HOT) : "") +
          text(x(p[1]), 204, p[0] === "cc" ? "C\u2212C" : "C\u2212H", hot ? ink("fill", HOT) : "");
      });
      out += '<circle ' + ink("fill", HOT) + ' cx="' + t.f2(x(v.energy)) + '" cy="214" r="4.5"/>' + text(52, 18, one.name, "").replace('text-anchor="middle" x="52.00"', 'x="12"');
      return out;
    },
  };
})());
