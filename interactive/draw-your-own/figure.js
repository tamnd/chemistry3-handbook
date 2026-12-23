/* Q1, chapter 7: a curve through five points in a box and its energy, from the areas of the slope squared and of the
   function squared, exact for straight pieces. The still picture is figs/Q1/q1-07-draw-your-own.py. */
chbFigure("draw-your-own", (function () {
  var W = 400, H = 210, CURVE = "#1D4ED8", BAR = "#6D28D9", LINE = "#1F2328";
  var F = { a: 0, b: 6, c: 0, d: 10, x0: 40, x1: 268, y0: 180, y1: 16 };
  var G = { a: 0, b: 1, c: 0, d: 3, x0: 322, x1: 388, y0: 180, y1: 16 };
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
  function heights(v) { return [0, v.a, v.b, v.c, v.d, v.e, 0]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y = heights(v), slope = 0, size = 0, k, e;
      for (k = 0; k < 6; k++) {
        slope += Math.pow(y[k + 1] - y[k], 2) * 6;
        size += (y[k] * y[k] + y[k] * y[k + 1] + y[k + 1] * y[k + 1]) / 18;
      }
      e = slope / size / (Math.PI * Math.PI);
      return { energy: e, over: 100 * (e - 1), say: e < 1.0245 ? "best" : e < 1.1 ? "near" : "rough" };
    },
    draw: function (v, m, t) {
      var out = [], y = heights(v), p = [], k, top = Math.min(m.energy, 2.92), vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k <= 10; k += 5) { out.push(line("tick", 24, Y(F, k), 30, Y(F, k))); out.push(text("num", 20, Y(F, k) + 4, String(k), "end")); }
      out.push('<rect class="ground" x="32" y="16" width="8" height="164"/><rect class="ground" x="268" y="16" width="8" height="164"/>');
      out.push(line("ref", 40, 180, 268, 180));
      for (k = 0; k < 7; k++) p.push(X(F, k).toFixed(1) + "," + Y(F, y[k]).toFixed(1));
      out.push('<polyline stroke-width="2.4" style="' + ink("stroke", CURVE) + ";" + ink("fill", CURVE) + ';fill-opacity:0.12" points="' + p.join(" ") + '"/>');
      for (k = 1; k < 6; k++) { out.push(dot(F, k, y[k], CURVE, 4.5)); out.push(text("num", X(F, k), 197, String(k))); }
      for (k = 0; k <= 3; k++) { out.push(line("tick", 314, Y(G, k), 320, Y(G, k))); out.push(text("num", 310, Y(G, k) + 4, String(k), "end")); }
      out.push('<rect x="338" y="' + t.f2(Y(G, top)) + '" width="34" height="' + t.f2(180 - Y(G, top)) + '" stroke-width="1" style="' + ink("stroke", BAR) + ";" + ink("fill", BAR) + ';fill-opacity:0.5"/>');
      out.push('<line x1="320" y1="' + t.f2(Y(G, 1)) + '" x2="392" y2="' + t.f2(Y(G, 1)) + '" stroke-width="2" style="' + ink("stroke", LINE) + '"/>');
      out.push(text("lab", 355, Math.max(12, Y(G, top) - 5), t.num(m.energy, 3)));
      out.push(text("lab", 355, 197, vi ? "năng lượng" : "energy"));
      return out.join("");
    },
  };
})());
