/* P4, chapter 6: A -> B -> C with a second step that gets faster; see figure.yaml. The colours are those of the volume (figs/P4/_p4.py). */
chbFigure("make-it-reactive", (function () {

  var W = 460, H = 232, A = "#1D4ED8", HID = "#86198F", C = "#B45309";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, hex) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  // the exact course of A <=> B, B -> C from A = 1, with k1 = 1
  function course(km, k2, x) {
    var s = 1 + km + k2, d = Math.sqrt(s * s - 4 * k2), f = (s + d) / 2, g = 2 * k2 / (s + d), ef = Math.exp(-f * x), eg = Math.exp(-g * x);
    var a = ((1 - g) * ef + (f - 1) * eg) / (f - g), b = (eg - ef) / (f - g);
    return [a, b, 1 - a - b];
  }
  // a plane with the time across and a part of the start upwards
  var L = 40, T = 24, E = 440, B = 190, END = 4;
  function X(x) { return L + (E - L) * x / END; }
  function Y(y) { return B - (B - T) * y; }
  function plane(out, t, vi) {
    [0, 0.25, 0.5, 0.75, 1].forEach(function (y) { if (y) out.push(line("grid", L, Y(y), E, Y(y))); out.push(text("num", L - 6, Y(y) + 3.5, t.num(y, y % 0.5 ? 2 : y % 1 ? 1 : 0), "end")); });
    [0, 1, 2, 3, 4].forEach(function (x) { if (x) out.push(line("grid", X(x), T, X(x), B)); out.push(text("num", X(x), B + 14, t.num(x, 0))); });
    out.push(line("axis", L, B, E + 8, B), line("axis", L, B, L, T - 8));
    out.push(text("lab", E + 8, B + 30, vi ? "thời gian, giờ" : "time, h", "end"), text("lab", L + 6, T - 9, vi ? "phần so với lượng ban đầu" : "part of the start", "start"));
  }
  function curve(t, fn, hex, w, dash) {
    var pts = [], i, x;
    for (i = 0; i <= 240; i++) { x = END * Math.pow(i / 240, 2); pts.push(t.f2(X(x)) + "," + t.f2(Y(fn(x)))); }
    return '<polyline fill="none" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.r;
      return { most: 100 * Math.pow(r, -r / (r - 1)), when: 60 * Math.log(r) / (r - 1), prod: 100 * course(0, r, 2)[2], say: r < 5 ? "big" : r < 40 ? "small" : "rare" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = m.when / 60, y = m.most / 100;
      plane(out, t, t.lang === "vi");
      out.push(curve(t, function (q) { return course(0, v.r, q)[0]; }, A, 1.6), curve(t, function (q) { return course(0, v.r, q)[2]; }, C, 1.6));
      out.push(curve(t, function (q) { return course(0, v.r, q)[1]; }, HID, 2.6), dot(X(x), Y(y), 4, HID));
      out.push(text("lab", X(1.35), Y(course(0, v.r, 1.35)[0]) - 7, "A", "start", A), text("lab", X(3.4), Y(course(0, v.r, 3.4)[2]) + 17, "C", "middle", C));
      out.push(text("lab", X(x) + 8, Y(y) - 7, "B", "start", HID));
      return out.join("");
    },
  };
})());
