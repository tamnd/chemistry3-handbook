/* Q1, chapter 9: hydrogen in a field F (in the unit of the atom), with the new function of eq:nud-new-cloud, the dipole 4.5 F
   and the energy -2.25 F^2. The still picture is figs/Q1/q1-09-pull-the-cloud.py. */
chbFigure("pull-the-cloud", (function () {
  var W = 400, H = 334, NEW = "#1D4ED8", OLD = "#64748B", DIPOLE = "#6D28D9", ENERGY = "#1F2328", FIELD = "#0F6868";
  var F = { a: -5, b: 5, c: 0, d: 1.1, x0: 40, x1: 360, y0: 150, y1: 22 };
  var G = { a: 0, b: 0.05, c: 0, d: 0.25, x0: 52, x1: 180, y0: 308, y1: 196 };
  var J = { a: 0, b: 0.05, c: -6, d: 0, x0: 252, x1: 380, y0: 308, y1: 196 };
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { dipole: 4.5 * v.F, energy: -2250 * v.F * v.F, pm: 4.5 * v.F * 52.9177, say: v.F < 0.0005 ? "none" : v.F < 0.0255 ? "weak" : "strong" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, z;
      function old(x) { return Math.exp(-Math.abs(x)); }
      function pulled(x) { return (1 - v.F * x * (1 + Math.abs(x) / 2)) * old(x); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(line("ref", 40, 150, 360, 150));
      out.push(curve(F, old, -5, 0, OLD, 1.6, "5 4") + curve(F, old, 0, 5, OLD, 1.6, "5 4") + curve(F, pulled, -5, 0, NEW, 2.4) + curve(F, pulled, 0, 5, NEW, 2.4));
      out.push(dot(F, 0, 0, ENERGY, 3.5) + text("lab", 200, 166, vi ? "hạt nhân" : "nucleus"));
      z = X(F, -m.dipole);
      out.push('<line stroke-width="2" style="' + ink("stroke", DIPOLE) + '" x1="' + z.toFixed(1) + '" x2="' + z.toFixed(1) + '" y1="138" y2="150"/>');
      out.push(text("lab", 350, 50, vi ? "không có trường" : "no field", "end", OLD) + text("lab", 350, 34, vi ? "trong trường" : "in the field", "end", NEW));
      if (v.F > 0) {
        k = 20 + 1400 * v.F;
        out.push('<path fill="none" stroke-width="2.4" style="' + ink("stroke", FIELD) + '" d="M50 40H' + (50 + k).toFixed(1) + "m-7 -5l7 5l-7 5" + '"/>');
        out.push(text("lab", 50, 30, vi ? "trường" : "field", "start", FIELD));
      }
      for (k = 0; k <= 2; k++) {
        out.push(line("tick", 46, Y(G, k / 10), 52, Y(G, k / 10)) + text("num", 43, Y(G, k / 10) + 4, t.num(k / 10, 1), "end"));
        out.push(line("tick", 246, Y(J, -3 * k), 252, Y(J, -3 * k)) + text("num", 243, Y(J, -3 * k) + 4, t.num(-3 * k, 0), "end"));
      }
      [G, J].forEach(function (f) {
        out.push(line("tick", f.x0, 308, f.x1, 308) + line("tick", f.x0, 196, f.x0, 308));
        out.push(text("num", f.x0, 323, t.num(0, 0)) + text("num", f.x1, 323, t.num(0.05, 2)));
      });
      out.push(curve(G, function (x) { return 4.5 * x; }, 0, 0.05, DIPOLE, 2.2) + curve(J, function (x) { return -2250 * x * x; }, 0, 0.05, ENERGY, 2.2));
      out.push(dot(G, v.F, m.dipole, DIPOLE, 5) + dot(J, v.F, m.energy, ENERGY, 5));
      out.push(text("lab", 116, 188, vi ? "lưỡng cực" : "dipole", "middle", DIPOLE) + text("lab", 316, 188, vi ? "năng lượng" : "energy", "middle", ENERGY));
      return out.join("");
    },
  };
})());
