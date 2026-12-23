/* Q1, chapter 9: two levels with the gap D and the coupling b, both in eV, and the shares of the two old states in the lower new one.
   The still picture is figs/Q1/q1-09-gap-closes.py. */
chbFigure("gap-closes", (function () {
  var W = 400, H = 318, UPPER = "#1D4ED8", LOWER = "#1F2328", OLD = "#64748B", ONE = "#6D28D9", TWO = "#0F766E";
  var F = { a: 0, b: 1, c: -1.6, d: 1.6, x0: 60, x1: 340, y0: 222, y1: 14 };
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
  function half(d, b) { return Math.sqrt(d * d / 4 + b * b); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = half(v.D, v.b), share = s > 0 ? 50 * (1 - v.D / (2 * s)) : 0;
      return { shift: s - v.D / 2, share: share,
        say: v.b === 0 ? "still" : v.D === 0 ? "equal" : v.b <= 0.1 * v.D ? "far" : "near" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, w;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = -1; k <= 1; k++) out.push(line("tick", 54, Y(F, k), 60, Y(F, k)) + text("num", 50, Y(F, k) + 4, t.num(k, 0), "end"));
      for (k = 0; k <= 2; k++) out.push(line("tick", X(F, k / 2), 222, X(F, k / 2), 227) + text("num", X(F, k / 2), 239, t.num(k / 2, 1)));
      out.push(line("tick", 60, 14, 60, 222) + line("tick", 60, 222, 340, 222) + text("lab", 200, 254, vi ? "độ ghép b (eV)" : "coupling b (eV)"));
      out.push(text("lab", 66, 18, "E (eV)", "start"));
      out.push(curve(F, function () { return v.D / 2; }, 0, 1, OLD, 1.4, "5 4") + curve(F, function () { return -v.D / 2; }, 0, 1, OLD, 1.4, "5 4"));
      out.push(curve(F, function (b) { return half(v.D, b); }, 0, 1, UPPER, 2.4) + curve(F, function (b) { return -half(v.D, b); }, 0, 1, LOWER, 2.4));
      out.push(line("ref", X(F, v.b), Y(F, half(v.D, v.b)), X(F, v.b), Y(F, -half(v.D, v.b))));
      out.push(dot(F, v.b, half(v.D, v.b), UPPER, 5) + dot(F, v.b, -half(v.D, v.b), LOWER, 5));
      w = 280 * m.share / 100;
      out.push('<rect x="60" y="280" height="14" width="' + (280 - w).toFixed(1) + '" style="' + ink("fill", ONE) + '"/>');
      out.push('<rect x="' + (340 - w).toFixed(1) + '" y="280" height="14" width="' + w.toFixed(1) + '" style="' + ink("fill", TWO) + '"/>');
      out.push(text("lab", 60, 274, vi ? "mức dưới: trạng thái 1" : "lower level: state 1", "start", ONE) + text("lab", 340, 274, vi ? "trạng thái 2" : "state 2", "end", TWO));
      out.push(text("num", 60, 310, t.num(100 - m.share, 1) + " %", "start") + text("num", 340, 310, t.num(m.share, 1) + " %", "end"));
      return out.join("");
    },
  };
})());
