/* O2, chapter 10: the drawings of the ion for one of five guests and one of three places. The still twin is figs/O2/o2-10-guest-chooser.py. The list of
   guests is closed, and the newcomer is always the letter E. */
chbFigure("guest-chooser", (function () {
  var W = 420, H = 178, B = 22, D = Math.PI / 180, BLUE = "#1D4ED8", GREEN = "#0F6868", BROWN = "#B45309";
  var GUESTS = [
    { name: "CH\u2083", pairs: 0, say: "push" }, { name: "OCH\u2083", pairs: 2, say: "pair" }, { name: "Cl", pairs: 3, say: "mixed" },
    { name: "CO\u2082CH\u2083", pairs: 0, say: "harm" }, { name: "N(CH\u2083)\u2083\u207a", pairs: 0, say: "harm" }];

  // The three arrangements of the ion with the newcomer at a place: the atom with the plus, and the two double bonds.
  function ion(place) {
    var a = [1, 2, 3, 4, 5].map(function (k) { return (place + k - 1) % 6 + 1; });
    return [[a[0], [[a[1], a[2]], [a[3], a[4]]]], [a[2], [[a[0], a[1]], [a[3], a[4]]]], [a[4], [[a[0], a[1]], [a[2], a[3]]]]];
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = GUESTS[v.guest - 1], meta = v.place === 2;
      return { drawings: !meta && g.pairs ? 4 : 3, under: meta ? 0 : 1, say: !meta ? g.say : g.say === "harm" ? "spared" : "apart" };
    },
    draw: function (v, m, t) {
      var g = GUESTS[v.guest - 1], place = v.place + 1, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], f = t.f2;
      var hue = g.say === "harm" ? BROWN : GREEN, set = ion(place).sort(function (p, q) { return (p[0] === 1) - (q[0] === 1); });
      if (m.drawings === 4) set.push([0, set[2][1]]);
      function line(p, q, hex, w) {
        out.push('<line x1="' + f(p[0]) + '" y1="' + f(p[1]) + '" x2="' + f(q[0]) + '" y2="' + f(q[1]) + '" stroke-linecap="round" stroke-width="' + (w || 1.6) + '" ' + (hex ? ink("stroke", hex) : 'stroke="currentColor"') + "/>");
      }
      function text(p, s, hex, size, anchor) {
        out.push('<text class="lab" x="' + f(p[0]) + '" y="' + f(p[1] + 0.35 * size) + '" text-anchor="' + (anchor || "middle") + '" ' +
          (hex ? ink("fill", hex).replace('style="', 'style="font-size:' + size + "px;") : 'style="font-size:' + size + 'px"') + ">" + s + "</text>");
      }
      function plus(p) {
        out.push('<circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="6" fill="none" stroke-width="1.3" ' + ink("stroke", BLUE) + "/>");
        line([p[0] - 3.2, p[1]], [p[0] + 3.2, p[1]], BLUE, 1.3);
        line([p[0], p[1] - 3.2], [p[0], p[1] + 3.2], BLUE, 1.3);
      }
      function dots(p, angle) {
        var c = Math.cos(angle * D), s = Math.sin(angle * D);
        [-2.6, 2.6].forEach(function (e) { out.push('<circle r="1.4" class="fill-ink" cx="' + f(p[0] + c - e * s) + '" cy="' + f(p[1] - s - e * c) + '"/>'); });
      }
      var step = 104, x0 = W / 2 - step * (set.length - 1) / 2 - 4;
      set.forEach(function (one, n) {
        var cx = x0 + step * n, cy = 104;
        function at(k, r) { var a = 60 * (k - 1) * D; return [cx + r * Math.sin(a), cy - r * Math.cos(a)]; }
        if (one[0] === 1) out.push('<rect x="' + f(cx - 34) + '" y="24" width="84" height="142" rx="5" fill="' + hue + '" fill-opacity="0.09" stroke-width="1.6" ' + ink("stroke", hue) + "/>");
        for (var k = 1; k < 7; k++) line(at(k, B), at(k + 1, B));
        one[1].forEach(function (d) {                                  // the second line of a double bond lies inside the ring
          var p = at(d[0], B), q = at(d[1], B), a = at(d[0], B - 5), b = at(d[1], B - 5), s = 0.1;
          line([a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1])], [b[0] + s * (a[0] - b[0]), b[1] + s * (a[1] - b[1])]);
        });
        var c1 = at(1, B), head = [cx, cy - B - 29];
        if (one[0] === 0) { line([cx - 2.3, c1[1]], [cx - 2.3, head[1] + 10]); line([cx + 2.3, c1[1]], [cx + 2.3, head[1] + 10]); }
        else line(c1, [cx, head[1] + 10]);
        text([cx + 0.5 - (g.name === "Cl" ? 6 : 5.5), head[1]], g.name, hue, 13.5, "start");
        if (g.pairs) {
          dots([cx - 10, head[1]], 180);
          if (one[0] === 0 && g.pairs === 2) plus([cx, head[1] - 17]);
          else dots([cx, head[1] - 10.5], 90);
          if (g.pairs === 3) { if (one[0] === 0) plus([cx + 18, head[1] - 4]); else dots([cx + 12, head[1]], 0); }
        }
        if (one[0] === 1) plus(at(1, B - 12)); else if (one[0]) plus(at(one[0], B + 13));
        var p = at(place, B), a = 60 * (place - 1), u = a - 32, w = a + 32;
        var e = [p[0] + 20 * Math.sin(u * D), p[1] - 20 * Math.cos(u * D)], h = [p[0] + 20 * Math.sin(w * D), p[1] - 20 * Math.cos(w * D)];
        if (place === 4) { var z = e; e = h; h = z; }
        function part(q, s) { return [p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])]; }
        line(p, part(e, 0.62), BLUE, 2.2);
        line(p, part(h, 0.62));
        text(part(e, 1.08), "E", BLUE, 14);
        text(part(h, 1.08), "H", "", 14);
        if (n) {
          var x = cx - 44;
          out.push('<path class="axis" d="M' + f(x - 7) + " " + cy + "H" + f(x + 7) + "M" + f(x - 3.5) + " " + (cy - 3) + "L" + f(x - 7) + " " + cy + "L" + f(x - 3.5) + " " + (cy + 3) + "M" + f(x + 3.5) + " " + (cy - 3) + "L" + f(x + 7) + " " + cy + "L" + f(x + 3.5) + " " + (cy + 3) + '"/>');
        }
      });
      return out.join("");
    },
  };
})());
