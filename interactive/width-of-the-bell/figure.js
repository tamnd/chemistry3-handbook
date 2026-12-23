/* Q1, chapter 7: a bell exp(-g r^2) for the electron of hydrogen and its energy against g, in hartree.
   The still picture is figs/Q1/q1-07-width-of-the-bell.py. */
chbFigure("width-of-the-bell", (function () {
  var W = 400, H = 334, BELL = "#1D4ED8", RIGHT = "#64748B", MOTION = "#BE123C", PULL = "#0F766E", SUM = "#1F2328";
  var F = { a: -4, b: 4, c: 0, d: 1.02, x0: 60, x1: 340, y0: 118, y1: 8 };
  var G = { a: 0, b: 1.5, c: -1.5, d: 1.5, x0: 60, x1: 340, y0: 312, y1: 158 };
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
  function motion(g) { return 1.5 * g; }
  function pull(g) { return -2 * Math.sqrt(2 * g / Math.PI); }
  function sum(g) { return motion(g) + pull(g); }
  function right(r) { return Math.exp(-Math.abs(r)) / Math.sqrt(Math.PI); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { motion: motion(v.g), pull: pull(v.g), sum: sum(v.g), say: v.g > 0.305 ? "narrow" : v.g < 0.255 ? "wide" : "best" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, n = Math.pow(2 * v.g / Math.PI, 0.75);
      function bell(r) { return n * Math.exp(-v.g * r * r); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(line("ref", 60, 118, 340, 118));
      out.push(curve(F, right, -4, 0, RIGHT, 1.6, "5 4") + curve(F, right, 0, 4, RIGHT, 1.6, "5 4"));
      out.push(curve(F, bell, -4, 4, BELL, 2.4));
      out.push(dot(F, 0, 0, SUM, 3.5));
      out.push(text("lab", 200, 134, vi ? "hạt nhân" : "nucleus"));
      out.push(text("lab", 334, 40, vi ? "hình chuông" : "the bell", "end", BELL));
      out.push(text("lab", 334, 56, vi ? "hàm đúng" : "the right function", "end", RIGHT));
      for (k = -1; k <= 1; k++) { out.push(line("tick", 54, Y(G, k), 60, Y(G, k))); out.push(text("num", 50, Y(G, k) + 4, t.num(k, 0), "end")); }
      for (k = 0; k <= 3; k++) { out.push(line("tick", X(G, k / 2), 312, X(G, k / 2), 317)); out.push(text("num", X(G, k / 2), 329, t.num(k / 2, 1))); }
      out.push(line("ref", 60, Y(G, 0), 340, Y(G, 0)) + line("tick", 60, 312, 340, 312));
      out.push(line("ref", 60, Y(G, -0.5), 340, Y(G, -0.5)));
      out.push(text("num", 345, Y(G, -0.5) + 4, t.num(-0.5, 1), "start"));
      out.push(curve(G, motion, 0, 1, MOTION, 2, "8 3 2 3") + curve(G, pull, 0, 0.88, PULL, 2, "5 4") + curve(G, sum, 0, 1.5, SUM, 2.4));
      out.push(line("ref", X(G, v.g), Y(G, Math.max(m.pull, -1.5)), X(G, v.g), Y(G, Math.min(m.motion, 1.5))));
      if (m.motion <= 1.5) out.push(dot(G, v.g, m.motion, MOTION));
      if (m.pull >= -1.5) out.push(dot(G, v.g, m.pull, PULL));
      out.push(dot(G, v.g, m.sum, SUM, 5));
      out.push(text("lab", X(G, 0.72), Y(G, 1.25), vi ? "chuyển động" : "motion", "end", MOTION));
      out.push(text("lab", X(G, 0.5), Y(G, -1.36), vi ? "lực hút" : "pull", "end", PULL));
      out.push(text("lab", X(G, 1.45), Y(G, 0.36), vi ? "tổng" : "sum", "end", SUM));
      return out.join("");
    },
  };
})());
