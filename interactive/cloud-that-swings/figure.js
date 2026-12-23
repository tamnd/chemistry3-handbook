/* Q1, chapter 3: the cloud of a sum of levels 1 and 2 of a box of 1 nm, at a time and with a share that the reader chooses; see figure.yaml. The colours are those of the
   volume (figs/Q1/_q1.py). */
chbFigure("cloud-that-swings", (function () {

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
  var E1 = 0.376030, E2 = 1.504121, PLANCK = 4.1356677;   // levels of a box of 1 nm in eV, and h in eV fs
  function parts(v) { return [Math.sqrt(1 - v.two / 100), Math.sqrt(v.two / 100), Math.cos(2 * Math.PI * (E2 - E1) * v.t / PLANCK)]; }
  function square(v, x) {
    var q = parts(v), a = Math.SQRT2 * Math.sin(Math.PI * x), b = Math.SQRT2 * Math.sin(2 * Math.PI * x);
    return q[0] * q[0] * a * a + q[1] * q[1] * b * b + 2 * q[0] * q[1] * a * b * q[2];
  }
  function model(v) {
    var q = parts(v), mix = 2 * q[0] * q[1] * q[2], still = v.two <= 0 || v.two >= 100;
    return { mean: 0.5 - 16 / (9 * Math.PI * Math.PI) * mix, left: 100 * (0.5 + 4 / (3 * Math.PI) * mix), energy: q[0] * q[0] * E1 + q[1] * q[1] * E2, swings: v.t * (E2 - E1) / PLANCK, say: still ? "still" : v.two === 50 ? "half" : "part" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, g;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [30, 26, 330, 178], [0, 0.25, 0.5, 0.75, 1], [0, 1, 2, 3, 4], '<tspan class="it">x</tspan> (nm)', vi ? "bình phương" : "the square", t, 0, function (x) { return x === 0 || x === 1 ? t.num(x, 0) : ""; }, function () { return ""; });
      out.push(cloud(f, function (x) { return square(v, x); }, 0, 1, "#6D28D9"), f.curve(function (x) { return square(v, x); }, 0, 1, "#6D28D9", 2.2));
      var x = f.X(m.mean);
      out.push('<path ' + ink("fill", "#1F2328") + ' d="M' + x.toFixed(1) + " 179L" + (x - 6).toFixed(1) + " 190L" + (x + 6).toFixed(1) + ' 190Z"/>', text("num", x, 202, t.num(m.mean, 2)));
      [[E1, "#0F6868", vi ? "mức 1" : "level 1"], [E2, "#BE123C", vi ? "mức 2" : "level 2"]].forEach(function (r, i) {
        var a = -2 * Math.PI * r[0] * v.t / PLANCK, y = 62 + 88 * i, on = i ? v.two > 0 : v.two < 100;
        out.push('<circle class="grid" fill="none" cx="400" cy="' + y + '" r="27"/>');
        if (on) out.push(line("", 400, y, 400 + 25 * Math.cos(a), y - 25 * Math.sin(a), ' stroke-width="2.4" ' + ink("stroke", r[1])), dot(400 + 25 * Math.cos(a), y - 25 * Math.sin(a), 3, r[1]));
        out.push(text("lab", 400, y + 43, r[2]));
      });
      return out.join("");
    },
  };
})());
