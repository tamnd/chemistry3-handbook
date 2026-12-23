/* Q1, chapter 9: a box of 1 nm with a bump of the height h (eV) in its middle tenth. The right answer comes from the condition that the
   function has no kink at the edge of the bump, and the first order is the area of the cloud on the bump times h.
   The still picture is figs/Q1/q1-09-add-a-bump.py. */
chbFigure("add-a-bump", (function () {
  var W = 400, H = 334, CLOUD = "#6D28D9", OLD = "#64748B", BUMP = "#BE123C", FIRST = "#1D4ED8", RIGHT = "#1F2328";
  var E1 = 0.37603, C = Math.PI * Math.PI / E1, SHARE = 0.1 + Math.sin(0.1 * Math.PI) / Math.PI;
  var F = { a: 0, b: 1, c: -1.6, d: 2.6, x0: 60, x1: 340, y0: 150, y1: 6 };
  var G = { a: -1, b: 2, c: -0.3, d: 0.42, x0: 60, x1: 340, y0: 312, y1: 176 };
  function X(f, v) { return f.x0 + (f.x1 - f.x0) * (v - f.a) / (f.b - f.a); }
  function Y(f, v) { return f.y0 - (f.y0 - f.y1) * (v - f.c) / (f.d - f.c); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, hex) {
    return '<text class="' + c + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  function curve(f, g, from, to, hex, width, dash) {
    var d = [], k, x;
    for (k = 0; k <= 160; k++) { x = from + (to - from) * k / 160; d.push(X(f, x).toFixed(1) + "," + Y(f, g(x)).toFixed(1)); }
    return '<polyline fill="none" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + ' style="' + ink("stroke", hex) + '" points="' + d.join(" ") + '"/>';
  }
  function dot(f, x, y, hex, r) { return '<circle cx="' + X(f, x).toFixed(1) + '" cy="' + Y(f, y).toFixed(1) + '" r="' + (r || 4) + '" style="' + ink("fill", hex) + '"/>'; }
  function middle(e, h) {
    var q = Math.sqrt(Math.abs(h - e) * C);
    return h > e ? { slope: q * Math.tanh(0.05 * q), f: function (s) { return Math.cosh(q * s) / Math.cosh(0.05 * q); } }
      : { slope: -q * Math.tan(0.05 * q), f: function (s) { return Math.cos(q * s) / Math.cos(0.05 * q); } };
  }
  function lowest(h) {
    var lo = 0.001, hi = 1.8, e, k, n;
    for (n = 0; n < 60; n++) {
      e = (lo + hi) / 2;
      k = Math.sqrt(e * C);
      if (k / Math.tan(0.45 * k) + middle(e, h).slope > 0) lo = e; else hi = e;
    }
    return e;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var first = SHARE * v.h, right = lowest(v.h) - E1;
      return { first: first, right: right, miss: 1000 * (right - first), say: Math.abs(v.h) < 0.005 ? "flat" : v.h > 0 ? "bump" : "hole" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, e = m.right + E1, q = Math.sqrt(e * C), mid = middle(e, v.h), n = 0, x;
      function wave(z) { var s = Math.abs(z - 0.5); return s < 0.05 ? mid.f(s) * Math.sin(0.45 * q) : Math.sin(q * (0.5 - s)); }
      for (k = 0; k < 400; k++) { x = wave((k + 0.5) / 400); n += x * x / 400; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X(F, 0.45).toFixed(1) + '" width="28" y="' + Y(F, Math.max(0, v.h)).toFixed(1) + '" height="' + Math.abs(Y(F, v.h) - Y(F, 0)).toFixed(1) + '" fill-opacity="0.45" style="' + ink("fill", BUMP) + '"/>');
      out.push(line("ref", 60, Y(F, 0), 340, Y(F, 0)) + line("tick", 60, 6, 60, Y(F, 0)) + line("tick", 340, 6, 340, Y(F, 0)));
      out.push(curve(F, function (z) { return 2 * Math.pow(Math.sin(Math.PI * z), 2); }, 0, 1, OLD, 1.6, "5 4"));
      out.push(curve(F, function (z) { return wave(z) * wave(z) / n; }, 0, 1, CLOUD, 2.4));
      out.push(text("lab", 66, 24, vi ? "đám mây" : "the cloud", "start", CLOUD) + text("lab", 66, 40, vi ? "lúc trước" : "before", "start", OLD));
      for (k = -1; k <= 2; k++) { out.push(line("tick", X(G, k), 312, X(G, k), 317) + text("num", X(G, k), 329, t.num(k, 0))); }
      for (k = -1; k <= 2; k++) { out.push(line("tick", 54, Y(G, k / 5), 60, Y(G, k / 5)) + text("num", 50, Y(G, k / 5) + 4, t.num(k / 5, 1), "end")); }
      out.push(line("tick", 60, 312, 340, 312) + line("ref", 60, Y(G, 0), 340, Y(G, 0)));
      out.push(curve(G, function (h) { return SHARE * h; }, -1, 2, FIRST, 2, "5 4") + curve(G, function (h) { return lowest(h) - E1; }, -1, 2, RIGHT, 2.4));
      out.push(dot(G, v.h, m.first, FIRST) + dot(G, v.h, m.right, RIGHT, 5));
      out.push(text("lab", X(G, 1.2), Y(G, 0.31), vi ? "bậc một" : "first order", "end", FIRST) + text("lab", X(G, 1.35), Y(G, 0.12), vi ? "đáp số đúng" : "right answer", "start", RIGHT));
      return out.join("");
    },
  };
})());
