/* P4, chapter 13: the way back to rest after a push, exact and by the law. See figure.yaml. The colours are those of the volume (figs/P4/_p4.py). */
chbFigure("push-the-mixture", (function () {

  var W = 460, H = 266, K1 = 1e6, KB = 1e3;                                                // L/(mol s) and 1/s, invented

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick; d digits for x
  function plane(out, box, xs, ys, xname, yname, d, t) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, t.num(y, 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, d))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 13, yname, "start"));
    return { X: X, Y: Y, path: function (pts, hex, w, extra) {
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "") + ' points="' +
        pts.map(function (p) { return t.f2(X(p[0])) + "," + t.f2(Y(p[1])); }).join(" ") + '"/>';
    } };
  }

  function tau(v) { return 1 / (K1 * v.sum / 1000 + KB); }
  function bend(v) { return K1 * tau(v) * v.sum / 2000 * v.size / 100; }                   // the square, as a part of the straight term

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = bend(v), seen = tau(v) * Math.log((Math.E + r) / (1 + r)), diff = 100 * (seen / tau(v) - 1);
      return { law: 1e6 * tau(v), curve: 1e6 * seen, diff: diff, say: v.size === 0 ? "none" : Math.abs(diff) < 3 ? "small" : diff < 0 ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", exact = [], law = [], r = bend(v), i, x, e, f, down = v.size < 0, a;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      a = down ? [-60, -40, -20, 0] : [0, 20, 40, 60];
      f = plane(out, [52, 36, 430, 222], [0, 500, 1000, 1500, 2000, 2500], a, "<tspan class=\"it\">t</tspan> (µs)", vi ? "dư so với cân bằng (% của A)" : "too much of A (% of A)", 0, t);
      for (i = 0; i <= 250; i++) {
        x = 10 * i; e = Math.exp(-x / m.law);
        law.push([x, v.size * e]); exact.push([x, v.size * e / (1 + r * (1 - e))]);
      }
      out.push(f.path(law, "#666666", 1.4, ' stroke-dasharray="6 4"'), f.path(exact, "#1D4ED8", 2.4));
      if (v.size !== 0) {
        out.push(line("alt", f.X(m.curve), f.Y(0), f.X(m.curve), f.Y(v.size / Math.E)));
        out.push('<circle r="4" cx="' + t.f2(f.X(m.curve)) + '" cy="' + t.f2(f.Y(v.size / Math.E)) + '" ' + ink("fill", "#BE123C") + "/>");
        out.push(text("lab", f.X(m.curve) + 9, f.Y(v.size / Math.E) + (down ? 14 : -6), vi ? "còn 37 phần trăm" : "37 percent left", "start"));
      }
      out.push(text("lab", 426, down ? 206 : 52, vi ? "liền: đường cong, đứt: định luật" : "full: the curve, dashed: the law", "end"));
      return out.join("");
    },
  };
})());
