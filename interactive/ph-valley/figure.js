/* P4, chapter 11: thirteen points of 1907 and a curve with three constants that the reader sets. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("ph-valley", (function () {

  var W = 460, H = 266, KW = 1.4e-14;
  var READ = [[1.0, 0.081512], [1.2218, 0.058255], [1.5229, 0.038914], [2.0, 0.027861], [2.301, 0.025789], [3.0, 0.022565], [6.9331, 0.024407], [8.1963, 0.075064], [8.3452, 0.102695], [8.3724, 0.087959], [8.4973, 0.113748], [8.5942, 0.147365], [8.6734, 0.162332]];                     // pH and k' in 1/min
  function law(v, ph) { var h = Math.pow(10, -ph); return v.floor / 1000 + v.acid * h + v.base * 1e4 * KW / h; }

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
      var gaps = READ.map(function (p) { return 100 * (law(v, p[0]) / p[1] - 1); }), sum = 0;
      function mean(lo, hi) { var s = 0, n = 0; READ.forEach(function (p, i) { if (p[0] >= lo && p[0] < hi) { s += gaps[i]; n++; } }); return Math.abs(s / n); }
      gaps.forEach(function (g) { sum += Math.abs(g); });
      return { typical: sum / 13, bottom: -0.5 * Math.log(v.base * 1e4 * KW / v.acid) / Math.LN10,
        say: sum / 13 < 7 ? "good" : mean(2.9, 7.5) > 12 ? "floor" : mean(0, 1.6) > mean(7.5, 14) ? "left" : "right" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", pts = [], i, y, f;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [54, 28, 424, 222], [0, 2, 4, 6, 8, 10], [-2, -1, 0], "pH", '<tspan class="it">k</tspan>′ (1/min)',
        function (e) { return t.num(Math.pow(10, e), -e); }, t);
      for (i = 0; i <= 200; i++) { y = Math.log(law(v, i / 20)) / Math.LN10; if (y <= 0) pts.push([i / 20, y]); }
      out.push(f.path(pts, "#0F766E", 2.2));
      READ.forEach(function (p) { out.push('<circle r="3.6" style="fill:var(--ink, #1a1a1a)" cx="' + t.f2(f.X(p[0])) + '" cy="' + t.f2(f.Y(Math.log(p[1]) / Math.LN10)) + '"/>'); });
      out.push(line("alt", f.X(m.bottom), f.Y(-2), f.X(m.bottom), f.Y(-1.2)), text("lab", f.X(m.bottom), f.Y(-1.2) - 5, vi ? "đáy" : "the bottom", "middle"));
      return out.join("");
    },
  };
})());
