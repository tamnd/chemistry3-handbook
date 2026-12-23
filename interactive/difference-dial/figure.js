/* P4, chapter 10: the number of carriers when branches race against ends. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("difference-dial", (function () {

  var W = 460, H = 246;
  function many(phi, t) { return phi === 0 ? t : Math.expm1(phi * t) / phi; }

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
      var phi = Math.round((v.branches - v.ends) * 10) / 10;
      return { phi: phi, ten: many(phi, 10), fifty: many(phi, 50), level: phi < 0 ? -1 / phi : 0,
        say: phi === 0 ? "border" : phi > 0 ? "away" : phi > -0.45 ? "near" : "calm" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", hex = m.phi < 0 ? "#1D4ED8" : m.phi > 0 ? "#B91C1C" : "#4B5563", pts = [], i, x, y, f;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [58, 26, 420, 204], [0, 10, 20, 30, 40, 50], [-1, 0, 1, 2, 3, 4], vi ? "thời gian" : "time", vi ? "số hạt mang" : "carriers",
        function (e) { return t.num(Math.pow(10, e), e < 0 ? 1 : 0); }, t);
      if (m.phi < 0) out.push(line("alt", f.X(0), f.Y(Math.log(m.level) / Math.LN10), f.X(50), f.Y(Math.log(m.level) / Math.LN10)));
      for (i = 0; i <= 500; i++) {
        x = 0.1 + i * 0.0998;
        y = Math.log(many(m.phi, x)) / Math.LN10;
        if (y > 4) break;
        if (y >= -1) pts.push([x, y]);
      }
      out.push(f.path(pts, hex, 2.2));
      out.push(text("lab", 414, 192, m.phi < 0 ? (vi ? "có mức dừng" : "there is a level") : (vi ? "không có mức dừng" : "no level"), "end", ' style="fill:' + hex + '"'));
      return out.join("");
    },
  };
})());
