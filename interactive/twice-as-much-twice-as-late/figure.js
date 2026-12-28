/* E3, chapter 7: the model oil of the section "A stick in the wheel". The peroxyl radicals r follow from the balance starts = n k_inh [AH] r + 2k_t r^2.
   Hydroperoxide comes from the chain and from the antioxidant, and the antioxidant is used up. */
chbFigure("twice-as-much-twice-as-late", (function () {
  var KP = 62, OIL = 2.15, KT = 8.8e6, KI = 3.5e6, N = 2, HOURS = 1200, TOP = 400;
  var W = 420, HIGH = 240, L = 46, R = 408, T = 28, D = 196, GREEN = "#15803D", GREY = "#6B7280", RED = "#B91C1C";
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function slope(ri) { return KP * OIL * Math.sqrt(ri / KT) * 3.6e6; }
  function run(guard, ri) {                                                       // [hour, mmol/L] until the top of the graph
    var a = guard, p = 0, out = [[0, 0]], h, dt = 0.5;
    function radicals(x) { var b = N * KI * Math.max(x, 0); return 2 * ri / (b + Math.sqrt(b * b + 4 * KT * ri)); }
    for (h = dt; h <= HOURS; h += dt) {
      var mid = Math.max(a - KI * Math.max(a, 0) * radicals(a) * 1800 * dt, 0), r = radicals(mid);
      p += (KP * OIL * r + KI * mid * r) * 3600 * dt;
      a = Math.max(a - KI * mid * r * 3600 * dt, 0);
      if (1000 * p > TOP) break;
      out.push([h, 1000 * p]);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + HIGH,
    model: function (v) {
      var ri = v.starts * 1e-9;
      return { lag: N * v.guard * 1e-3 / ri / 3600, slope: slope(ri), say: v.starts !== 2 ? "starts" : v.guard === 0 ? "none" : v.guard === 1 ? "same" : "parallel" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HIGH + '"/>'];
      function x(h) { return L + (R - L) * h / HOURS; }
      function y(p) { return D - (D - T) * p / TOP; }
      function line(p, q, r, s, more) { out.push('<line class="line" x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      function words(p, q, s, more, anchor) { out.push('<text class="lab" text-anchor="' + (anchor || "middle") + '" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || 'style="font-size:12px"') + ">" + s + "</text>"); }
      function path(points, hex, wide, dash) { out.push('<path d="M' + points.map(function (z) { return t.f2(x(z[0])) + " " + t.f2(y(z[1])); }).join(" L") + '" fill="none" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="6 4"' : "") + " " + ink("stroke", hex) + "/>"); }
      line(L, D, R, D); line(L, D, L, T - 6);
      [0, 200, 400, 600, 800, 1000, 1200].forEach(function (h) { line(x(h), D, x(h), D + 4); words(x(h) - (h === 1200 ? 6 : 0), D + 17, h); });
      [0, 100, 200, 300, 400].forEach(function (p) { line(L - 4, y(p), L, y(p)); words(L - 7, y(p) + 4, p, null, "end"); });
      words(L - 38, 14, "ROOH, mmol/L", null, "start");
      words((L + R) / 2, HIGH - 8, "t / h");
      path(run(1e-3, 2e-9), GREY, 1.8, true);
      path(run(v.guard * 1e-3, v.starts * 1e-9), GREEN, 2.8);
      if (v.guard > 0 && m.lag <= HOURS) {
        line(x(m.lag), D, x(m.lag), D - 26, 'style="stroke-dasharray:3 3"');
        words(x(m.lag) + (m.lag > 140 ? -2 : 12), D - 32, "t = " + Math.round(m.lag), ink("fill", RED, "font-size:12px"), m.lag > 140 ? "end" : "start");
      }
      return out.join("");
    }
  };
})());
