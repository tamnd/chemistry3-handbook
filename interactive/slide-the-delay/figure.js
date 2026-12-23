/* P4, chapter 13: three bands at the moment of the second flash, and their heights as points against the delay. See figure.yaml. The colours are those
   of the volume (figs/P4/_p4.py). */
chbFigure("slide-the-delay", (function () {

  var W = 460, H = 262, LIFE = 2;                                                          // µs
  var BANDS = [["#1D4ED8", 420, 26], ["#86198F", 530, 22], ["#B45309", 640, 28]];          // colour, place and width in nm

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

  function heights(d) {                                                                    // of the three bands, in percent of a common scale
    var x = d < 0 ? 0 : Math.exp(-d / LIFE);
    return [d < 0 ? 100 : 55, 76.5 * x, d < 0 ? 0 : 67.5 * (1 - x)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.delay < 0 ? 0 : 100 * Math.exp(-v.delay / LIFE), p = v.delay < 0 ? 0 : 100 - x;
      return { hidden: x, product: p, say: v.delay < 0 ? "before" : x > p ? "early" : x > 5 ? "late" : "end" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, g, h = heights(v.delay), d, all = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [36, 40, 206, 212], [350, 450, 550, 650, 750], [0, 100], vi ? "bước sóng (nm)" : "wavelength (nm)", vi ? "ánh sáng bị lấy đi" : "light taken away", 0, t);
      BANDS.forEach(function (b, i) {
        var pts = [], k, w;
        for (k = -30; k <= 30; k++) { w = b[1] + 3 * b[2] * k / 30; if (w >= 350) { pts.push([w, h[i] * Math.exp(-0.5 * Math.pow((w - b[1]) / b[2], 2))]); } }
        out.push(f.path(pts, b[0], 2.2));
      });
      g = plane(out, [262, 40, 436, 212], [-2, 0, 2, 4, 6, 8, 10], [0, 100], vi ? "độ trễ (µs)" : "delay (µs)", vi ? "chiều cao của mỗi dải" : "height of each band", 0, t);
      for (d = -1; d <= v.delay + 1e-9; d += 0.5) { all.push(d); }
      all.forEach(function (d) {
        heights(d).forEach(function (y, i) { out.push('<circle r="' + (d > v.delay - 0.25 ? 4.4 : 2.4) + '" cx="' + t.f2(g.X(d)) + '" cy="' + t.f2(g.Y(y)) + '" ' + ink("fill", BANDS[i][0]) + "/>"); });
      });
      out.push(line("alt", g.X(0), g.Y(0), g.X(0), g.Y(100)), text("lab", g.X(0) + 4, 52, vi ? "chớp thứ nhất" : "first flash", "start"));
      return out.join("");
    },
  };
})());
