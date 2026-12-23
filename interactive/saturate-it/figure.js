/* P4, chapter 11: twenty pockets and the point on the curve. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("saturate-it", (function () {

  var W = 460, H = 306;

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
      var part = v.s / (v.k + v.s);
      return { full: 100 * part, rate: 10 * v.e * part, factor: 2 * (v.k + v.s) / (v.k + 2 * v.s), pockets: Math.floor(20 * part + 0.5),
        say: v.s === 0 ? "none" : part < 0.3 ? "few" : part < 0.7 ? "half" : "most" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", pts = [], i, x, y, f, on;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 20; i++) {
        x = 44 + 40 * (i % 10); y = 22 + 34 * Math.floor(i / 10); on = (i * 7) % 20 < m.pockets;
        out.push('<path fill="none" stroke-width="2" ' + ink("stroke", "#0F766E") + ' d="M' + (x - 11) + " " + (y - 6) + " A 12.5 12.5 0 1 0 " + (x + 11) + " " + (y - 6) + '"/>');
        if (on) out.push('<circle r="7" ' + ink("fill", "#1D4ED8") + ' cx="' + x + '" cy="' + (y - 3) + '"/>');
      }
      f = plane(out, [44, 104, 420, 264], [0, 5, 10, 15, 20], [0, 10, 20, 30], "[S] (mmol/L)", vi ? "tốc độ" : "rate", function (z) { return t.num(z, 0); }, t);
      for (i = 0; i <= 200; i++) { x = i / 10; pts.push([x, 10 * v.e * x / (v.k + x)]); }
      out.push(line("alt", f.X(0), f.Y(10 * v.e), f.X(20), f.Y(10 * v.e)), f.path(pts, "#0F766E", 2.2));
      out.push('<circle r="4.5" style="fill:var(--ink, #1a1a1a)" cx="' + t.f2(f.X(v.s)) + '" cy="' + t.f2(f.Y(m.rate)) + '"/>');
      return out.join("");
    },
  };
})());
