/* Q1, chapter 7: a mixture of two states of the box in a box with a step in the floor, and its energy against the ratio.
   The still picture is figs/Q1/q1-07-mix-two.py. */
chbFigure("mix-two", (function () {
  var W = 400, H = 220, ONE = "#1D4ED8", TWO = "#C2410C", SUM = "#1F2328", ENERGY = "#BE123C", GREY = "#64748B";
  var A = 8 / (3 * Math.PI);
  var F = { a: 0, b: 1, c: -2, d: 2.4, x0: 16, x1: 176, y0: 196, y1: 10 };
  var G = { a: -1, b: 1.5, c: 1, d: 5, x0: 230, x1: 388, y0: 190, y1: 18 };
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
  function psi(j, x) { return Math.SQRT2 * Math.sin(j * Math.PI * x); }
  function energy(t) { return (2 + 5 * t * t - 2 * A * t) / (1 + t * t); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = energy(v.t), say = "good";
      if (Math.abs(v.t) < 0.005) say = "none";
      else if (v.t < 0) say = "other";
      else if (Math.abs(v.t - 0.2633) < 0.025) say = "best";
      else if (e > 2) say = "much";
      return { energy: e, left: 100 * (0.5 + A * v.t / (1 + v.t * v.t)), say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, n = 1 / Math.sqrt(1 + v.t * v.t), vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect class="ground" x="8" y="10" width="8" height="186"/><rect class="ground" x="176" y="10" width="8" height="186"/>');
      out.push(line("ref", 16, Y(F, 0), 176, Y(F, 0)));
      out.push(curve(F, function (x) { return n * psi(1, x); }, 0, 1, ONE, 1.5, "5 4"));
      out.push(curve(F, function (x) { return n * v.t * psi(2, x); }, 0, 1, TWO, 1.5, "8 3 2 3"));
      out.push(curve(F, function (x) { return n * (psi(1, x) + v.t * psi(2, x)); }, 0, 1, SUM, 2.6));
      out.push('<text class="lab" x="22" y="180" text-anchor="start" style="' + ink("fill", ONE) + '">c₁ψ₁</text>');
      out.push('<text class="lab" x="58" y="180" text-anchor="start" style="' + ink("fill", TWO) + '">c₂ψ₂</text>');
      out.push(text("lab", 170, 180, vi ? "hỗn hợp" : "mixture", "end", SUM));
      for (k = 1; k <= 5; k++) { out.push(line("tick", 224, Y(G, k), 230, Y(G, k))); out.push(text("num", 220, Y(G, k) + 4, String(k), "end")); }
      for (k = -1; k <= 1; k++) { out.push(line("tick", X(G, k), 190, X(G, k), 195)); out.push(text("num", X(G, k), 208, t.num(k, 0))); }
      out.push(line("ref", 230, 190, 388, 190) + line("ref", 230, Y(G, 2), 388, Y(G, 2)));
      out.push(curve(G, energy, -1, 1.5, ENERGY, 2.2));
      out.push(dot(G, v.t, m.energy, SUM, 5));
      out.push(text("lab", 388, 14, (vi ? "năng lượng " : "energy ") + t.num(m.energy, 3), "end"));
      return out.join("");
    },
  };
})());
