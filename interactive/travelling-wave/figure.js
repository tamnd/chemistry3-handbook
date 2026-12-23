/* Q1, chapter 3: the two parts of a wave with one energy that travels, its flat square, and the hand at the place zero; see figure.yaml. The colours are those of the
   volume (figs/Q1/_q1.py). */
chbFigure("travelling-wave", (function () {

  var W = 460, H = 226;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex, extra) { return '<circle r="' + r.toFixed(2) + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"' + (extra || "") + "/>"; }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick
  function plane(out, box, xs, ys, xname, yname, t, digits, xn, yn) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, yn ? yn(y) : t.num(y, digits || 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, xn ? xn(x) : t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, curve: function (f, a, b, hex, w) {
      var pts = [], i, x;
      for (i = 0; i <= 120; i++) { x = a + (b - a) * i / 120; pts.push(t.f2(X(x)) + "," + t.f2(Y(f(x)))); }
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>';
    } };
  }
  function cloud(f, g, a, b, hex, y0) {
    var pts = [], i, x;
    for (i = 0; i <= 160; i++) { x = a + (b - a) * i / 160; pts.push(f.X(x).toFixed(2) + "," + f.Y(g(x)).toFixed(2)); }
    return '<polygon stroke="none" fill-opacity="0.2" ' + ink("fill", hex) + ' points="' + f.X(a).toFixed(2) + "," + f.Y(y0 || 0).toFixed(2) + " " + pts.join(" ") + " " + f.X(b).toFixed(2) + "," + f.Y(y0 || 0).toFixed(2) + '"/>';
  }
  var B = 0.0380998, PLANCK = 4.1356677;              // hbar^2/(2 m_e) in eV nm^2, and h in eV fs
  function model(v) {
    var k = Math.sqrt(v.e / B);
    return { k: k, lam: 2 * Math.PI / k, turn: PLANCK / v.e, way: v.e * v.t / PLANCK, say: v.dir > 0 ? "right" : "left" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, g;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var w = 2 * Math.PI * m.way, r, a = -w;
      f = plane(out, [36, 26, 340, 118], [0, 1, 2, 3], [-1, 0, 1], "", vi ? "hai phần" : "the two parts", t, 0, function () { return ""; });
      out.push(line("axis", 36, f.Y(0), 340, f.Y(0)));
      out.push('<g stroke-dasharray="6 4">' + f.curve(function (x) { return Math.sin(v.dir * m.k * x - w); }, 0, 3, "#64748B", 1.7) + "</g>", f.curve(function (x) { return Math.cos(v.dir * m.k * x - w); }, 0, 3, "#0F6868", 2.2));
      g = plane(out, [36, 150, 340, 190], [0, 1, 2, 3], [0, 1], '<tspan class="it">x</tspan> (nm)', vi ? "bình phương" : "the square", t, 0);
      out.push(cloud(g, function () { return 0.999; }, 0, 3, "#6D28D9"), g.curve(function () { return 1; }, 0, 3, "#6D28D9", 2.2));
      out.push('<circle class="grid" fill="none" cx="404" cy="72" r="36"/>', line("", 404, 72, 404 + 34 * Math.cos(a), 72 - 34 * Math.sin(a), ' stroke-width="2.4" ' + ink("stroke", "#1F2328")), dot(404 + 34 * Math.cos(a), 72 - 34 * Math.sin(a), 3.4, "#1F2328"));
      out.push(text("lab", 404, 126, vi ? "kim tại" : "the hand at"), text("lab", 404, 141, '<tspan class="it">x</tspan> = 0'));
      out.push(text("lab", 338, 20, v.dir > 0 ? (vi ? "đi sang phải" : "to the right") : (vi ? "đi sang trái" : "to the left"), "end"));
      return out.join("");
    },
  };
})());
