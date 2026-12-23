/* P4, chapter 11: how full a surface is, and the order as a slope. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("surface-fill-dial", (function () {

  var W = 460, H = 266;
  function lg(x) { return Math.log(x) / Math.LN10; }
  function part(e) { var x = Math.pow(10, e); return x / (1 + x); }

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick; name(y) writes a tick of y
  function plane(out, box, xs, ys, xname, yname, name, t) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, name(y), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, path: function (pts, hex, w, extra) {
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "") + ' points="' +
        pts.map(function (p) { return t.f2(X(p[0])) + "," + t.f2(Y(p[1])); }).join(" ") + '"/>';
    } };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = Math.pow(10, v.e);
      return { kp: x, theta: 100 * x / (1 + x), order: 1 / (1 + x), say: v.e < -0.8 ? "empty" : v.e > 0.8 ? "full" : "between" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", pts = [], i, f, y = lg(part(v.e)), a, b, taken = Math.floor(0.22 * m.theta + 0.5);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 22; i++) {
        out.push('<rect x="' + (50 + 17 * i) + '" y="8" width="15" height="15" fill="none" stroke-width="1" ' + ink("stroke", "#4B5563") + "/>");
        if ((i * 7) % 22 < taken) out.push('<circle r="5.5" ' + ink("fill", "#1D4ED8") + ' cx="' + (57.5 + 17 * i) + '" cy="15.5"/>');
      }
      f = plane(out, [54, 50, 424, 224], [-2, -1, 0, 1, 2], [-2, -1, 0], vi ? "số mũ của Kp" : "power of ten of Kp", '<tspan class="it">θ</tspan>',
        function (e) { return t.num(Math.pow(10, e), -e); }, t);
      for (i = -100; i <= 100; i++) if (lg(part(i / 50)) >= -2.0044) pts.push([i / 50, Math.max(lg(part(i / 50)), -2)]);
      out.push(f.path(pts, "#0F766E", 2.2));
      a = Math.max(-0.5, -2 - v.e, (-2 - y) / m.order); b = Math.min(0.5, 2 - v.e);
      out.push(line("", f.X(v.e + a), f.Y(y + a * m.order), f.X(v.e + b), f.Y(y + b * m.order), ' stroke-width="2.4" ' + ink("stroke", "#86198F")));
      out.push('<circle r="4.5" style="fill:var(--ink, #1a1a1a)" cx="' + t.f2(f.X(v.e)) + '" cy="' + t.f2(f.Y(Math.max(y, -2))) + '"/>');
      return out.join("");
    },
  };
})());
