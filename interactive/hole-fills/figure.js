/* P8, chapter 7: one round hole in nitrogen at 77 K, on the way up and on the way down, and the filled part of the hole against the
   relative pressure; see figure.yaml. The still picture is figs/P8/p8-07-pictures.py (fills). */
chbFigure("hole-fills", (function () {
  var W = 420, H = 250, X0 = 292, X1 = 408, Y0 = 192, Y1 = 44, MID = 118, S = 5.2, WATER = "#0369A1", PRICE = "#B45309", STONE = "#9CA3AF";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function coat(x) { return 0.354 * Math.pow(5 / -Math.log(x), 1 / 3); }
  function width(x, face) { return 2 * (0.953 / face / -Math.log(x) + coat(x)); }
  function rest(d, face) {
    var a = 1e-4, b = 1 - 1e-7, k, m;
    for (k = 0; k < 80; k += 1) { m = (a + b) / 2; if (width(m, face) < d) a = m; else b = m; }
    return a;
  }
  function part(x, d, full) { return x >= full ? 100 : 100 * (1 - Math.pow(1 - 2 * coat(x) / d, 2)); }
  function px(x) { return X0 + (X1 - X0) * x; }
  function py(q) { return Y0 - (Y0 - Y1) * q / 100; }
  function rect(x, y, w, h, more) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" ' + more + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var up = rest(v.d, 2), down = rest(v.d, 1);
      return { t: coat(v.x), up: up, down: down, filled: part(v.x, v.d, up), kept: part(v.x, v.d, down), say: v.x >= up ? "full" : v.x >= down ? "between" : "open" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect(0, 0, W, H, 'class="bg"')], h = S * v.d / 2, g = S * m.t;
      [[8, vi ? "đường lên" : "way up", v.x >= m.up], [134, vi ? "đường xuống" : "way down", v.x >= m.down]].forEach(function (q) {
        var x = q[0], w = 112;
        out.push(text("lab", x + w / 2, 30, q[1]));
        out.push(rect(x, Y1, w, Y0 - Y1, 'fill-opacity="0.4" ' + ink("fill", STONE)));
        out.push(rect(x, MID - h, w, 2 * h, 'class="bg"'));
        if (q[2]) out.push(rect(x, MID - h, w, 2 * h, 'fill-opacity="0.45" ' + ink("fill", WATER)));
        else [MID - h, MID + h - g].forEach(function (y) { out.push(rect(x, y, w, g, 'fill-opacity="0.45" ' + ink("fill", WATER))); });
        [MID - h, MID + h].forEach(function (y) { out.push('<line class="axis" x1="' + x + '" x2="' + (x + w) + '" y1="' + y.toFixed(1) + '" y2="' + y.toFixed(1) + '"/>'); });
        out.push(text("lab", x + w / 2, 208, q[2] ? (vi ? "đầy" : "full") : (vi ? "một lớp phủ" : "a coat")));
      });
      out.push('<line class="axis" stroke-width="2" x1="8" x2="' + (8 + 5 * S) + '" y1="234" y2="234"/>', text("num", 14 + 5 * S, 238, "5 nm", "start"));
      out.push(text("lab", W - 6, 30, vi ? "phần đầy, %" : "filled part, %", "end"));
      [0, 50, 100].forEach(function (q) {
        out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(q) + '" y2="' + py(q) + '"/>', text("num", X0 - 5, py(q) + 4, t.num(q, 0), "end"));
      });
      [0, 0.5, 1].forEach(function (q) { out.push(text("num", px(q), Y0 + 15, t.num(q, q === 0.5 ? 1 : 0))); });
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>', '<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push(text("lab", (X0 + X1) / 2 - 4, Y0 + 33, vi ? "áp suất tương đối x" : "relative pressure x"));
      [[m.up, WATER, ""], [m.down, PRICE, ' stroke-dasharray="5 3"']].forEach(function (q) {
        var d = [], k, x;
        for (k = 1; k <= 60; k += 1) { x = 0.01 + (q[0] - 0.0101) * k / 60; d.push((k > 1 ? "L" : "M") + px(x).toFixed(1) + " " + py(part(x, v.d, q[0])).toFixed(1)); }
        d.push("L" + px(q[0]).toFixed(1) + " " + py(100) + "L" + X1 + " " + py(100));
        out.push('<path fill="none" stroke-width="2"' + q[2] + " " + ink("stroke", q[1]) + ' d="' + d.join("") + '"/>');
      });
      out.push('<line class="ref" x1="' + px(v.x).toFixed(1) + '" x2="' + px(v.x).toFixed(1) + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      [[m.kept, PRICE], [m.filled, WATER]].forEach(function (q) { out.push('<circle r="4" ' + ink("fill", q[1]) + ' cx="' + px(v.x).toFixed(1) + '" cy="' + py(q[0]).toFixed(1) + '"/>'); });
      return out.join("");
    },
  };
})());
