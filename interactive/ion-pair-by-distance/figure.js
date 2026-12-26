/* O3, chapter 11: two ions that part in a liquid, and the energy of the pair at the same distance. The still picture is
   figs/O3/o3-11-three-kinds-of-pairs.py. */
chbFigure("ion-pair-by-distance", (function () {
  var W = 420, H = 300, X0 = 52, X1 = 392, Y0 = 122, Y1 = 262, DEEP = 30, EPS = [6.25, 24.3, 32.7, 78.4], PULL = 1389.35, RT = 2.479;
  var PLUS = ["#E0E7FF", "#1D4ED8", "R⁺"], MINUS = ["#FCE7EC", "#BE123C", "X⁻"];
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = PULL / (EPS[v.liquid - 1] * v.r);
      return { energy: w, ratio: w / RT, say: v.r < 6 ? "contact" : v.r < 9 ? "one" : w > RT ? "held" : "free" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], px = (X1 - X0) / 30, k, eps = EPS[v.liquid - 1], n = Math.floor((v.r - 3) / 3), r = 1.5 * px, s = "", x;
      function X(a) { return t.f2(X0 + px * a); }
      function Y(w) { return t.f2(Y0 + (Y1 - Y0) * w / DEEP); }
      function ion(a, kind) {
        out.push('<circle cx="' + X(a) + '" cy="44" r="' + t.f2(r) + '" fill="' + kind[0] + '" stroke="' + kind[1] + '" stroke-width="1.8"/><text class="lab" x="' + X(a) + '" y="49" text-anchor="middle" style="stroke:none;fill:' + kind[1] + '">' + kind[2] + "</text>");
      }
      for (k = 1; k <= n; k++) out.push('<circle cx="' + X(v.r * k / (n + 1)) + '" cy="44" r="' + t.f2(r) + '" fill="#E5E7EB" stroke="#6B7280" stroke-width="1"/>');
      ion(0, PLUS);
      ion(v.r, MINUS);
      for (k = 0; k <= 30; k += 5) out.push('<line class="grid" x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + X(k) + '" y="' + (Y1 + 17) + '" text-anchor="middle">' + k + "</text>");
      for (k = 0; k <= DEEP; k += 10) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(k) + '" y2="' + Y(k) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(+Y(k) + 4) + '" text-anchor="end">' + (k ? "−" + k : 0) + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/><line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>');
      out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(RT) + '" y2="' + Y(RT) + '" stroke="#B45309" stroke-width="1.3" stroke-dasharray="2 3"/>');
      for (x = Math.max(3, PULL / (eps * DEEP)), k = 0; k <= 120; k++) s += (k ? "L" : "M") + X(x + (30 - x) * k / 120) + " " + Y(PULL / (eps * (x + (30 - x) * k / 120)));
      out.push('<path d="' + s + '" fill="none" stroke="#0F6868" stroke-width="2.4"/>');
      out.push('<line x1="' + X(v.r) + '" x2="' + X(v.r) + '" y1="' + t.f2(44 + r + 2) + '" y2="' + Y(Math.min(m.energy, DEEP)) + '" stroke="#6B7280" stroke-width="1.1" stroke-dasharray="2 3"/>');
      if (m.energy <= DEEP) out.push('<circle cx="' + X(v.r) + '" cy="' + Y(m.energy) + '" r="4.8" fill="#B91C1C"/>');
      else out.push('<path d="M' + t.f2(+X(v.r) - 6) + " " + (Y1 - 11) + "h12l-6 10z" + '" fill="#B91C1C"/>');
      out.push('<text class="lab" x="' + (X0 - 42) + '" y="' + (Y0 - 16) + '">kJ/mol</text>');
      out.push('<text class="lab" x="' + X1 + '" y="' + t.f2(+Y(RT) + 17) + '" text-anchor="end" style="fill:#B45309"><tspan font-style="italic">RT</tspan></text>');
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y1 + 34) + '" text-anchor="end">' + (t.lang === "vi" ? "khoảng cách, Å" : "distance, Å") + "</text>");
      return out.join("");
    },
  };
})());
