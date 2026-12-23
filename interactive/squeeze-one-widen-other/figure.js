/* Q1, chapter 3: the chance of each place and of each momentum for a bell and for level 1 of a box, with a spread that the reader sets; see figure.yaml. The colours are those of the
   volume (figs/Q1/_q1.py). */
chbFigure("squeeze-one-widen-other", (function () {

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
  var B = 0.0380998, BOX = Math.sqrt(1 / 12 - 1 / (2 * Math.PI * Math.PI));   // hbar^2/(2 m_e) in eV nm^2; the spread of level 1 in parts of the box
  function hill(x, s) { return Math.exp(-x * x / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI)); }
  function place(v, x) { var L = v.s / BOX, c; if (!v.box) return hill(x, v.s); c = Math.cos(Math.PI * x / L); return Math.abs(x) < L / 2 ? 2 / L * c * c : 0; }
  function momentum(v, p) {
    var L = v.s / BOX, q = p * L, c, d;
    if (!v.box) return hill(p, 1 / (2 * v.s));
    d = Math.PI * Math.PI - q * q;
    if (Math.abs(d) < 1e-6) return L / (4 * Math.PI);
    c = Math.cos(q / 2);
    return 4 * Math.PI * L * c * c / (d * d);
  }
  function model(v) {
    var dp = v.box ? Math.PI * BOX / v.s : 1 / (2 * v.s);
    return { dp: dp, product: v.s * dp, energy: B * dp * dp, say: v.box ? "box" : "bell" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, g;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [22, 26, 214, 178], [-0.6, -0.3, 0, 0.3, 0.6], [0, 2, 4, 6, 8], '<tspan class="it">x</tspan> (nm)', vi ? "xác suất của mỗi nơi" : "chance of each place", t, 0, function (x) { return t.num(x, x ? 1 : 0); }, function () { return ""; });
      out.push(cloud(f, function (x) { return place(v, x); }, -0.6, 0.6, "#6D28D9"), f.curve(function (x) { return place(v, x); }, -0.6, 0.6, "#6D28D9", 2.2));
      g = plane(out, [244, 26, 436, 178], [-20, -10, 0, 10, 20], [0, 0.1, 0.2, 0.3, 0.4], '<tspan class="it">p</tspan> (ħ/nm)', vi ? "xác suất của mỗi động lượng" : "chance of each momentum", t, 0, null, function () { return ""; });
      function low(p) { return Math.min(0.42, momentum(v, p)); }
      out.push(cloud(g, low, -20, 20, "#BE123C"), g.curve(low, -20, 20, "#BE123C", 2.2));
      [[f, v.s, "#6D28D9"], [g, m.dp, "#BE123C"]].forEach(function (r) { var a = r[0].X(-r[1]), b = r[0].X(r[1]); out.push(line("", a, 171, b, 171, ' stroke-width="3" ' + ink("stroke", r[2]))); });
      return out.join("");
    },
  };
})());
