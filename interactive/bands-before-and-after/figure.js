/* M3, chapter 6: the two bands across a p-n junction in silicon, 1e17 foreign atoms in 1 cm3 on both sides, 300 K. The step is U_b - U, the zone goes with its root.
   The still twin is figs/M3/m3-06-bands-before-and-after.py. */
chbFigure("bands-before-and-after", (function () {
  var W = 440, H = 300, X0 = 40, X1 = 400, MID = 220, BLUE = "#1D4ED8", RED = "#BE123C", EV = 52, NM = 0.72, GAP = 1.12, Y0 = 282;
  var VT = 8.617333e-5 * 300, UB = VT * Math.log(1e14), E = 1.602177e-19, EPS = 11.7 * 8.854188e-12;
  function zone(up) { return 1e9 * Math.sqrt(4 * EPS * up / (E * 1e23)); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + ' 82%, var(--ink, #1a1a1a))'; }
  function bend(x, half) {
    var s = Math.max(-1, Math.min(1, (x - MID) / half));
    return s < 0 ? 0.5 * (1 + s) * (1 + s) : 1 - 0.5 * (1 - s) * (1 - s);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var up = UB - v.u;
      return { up: up, wide: zone(up), tens: v.u / (VT * Math.LN10), say: v.u > 0.575 ? "low" : v.u > 0.001 ? "forward" : v.u < -0.001 ? "back" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, half = Math.max(3, NM * m.wide / 2), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], line = "", up = "", x, y, i, low = Y0 - 22;
      function lower(q) { return low - EV * m.up * bend(q, half); }
      for (x = X0; x <= X1; x += 3) { line += (x === X0 ? "M" : "L") + x + " " + f2(lower(x)); up += (x === X0 ? "M" : "L") + x + " " + f2(lower(x) - EV * GAP); }
      function shift(d, g) {
        var p = "", q;
        for (q = X0; q <= X1; q += 3) p += (q === X0 ? "M" : "L") + q + " " + f2(lower(q) - g);
        for (q = X1; q >= X0; q -= 3) p += "L" + q + " " + f2(lower(q) - g + d);
        return p + "Z";
      }
      out.push('<rect x="' + f2(MID - half) + '" y="24" width="' + f2(2 * half) + '" height="' + (Y0 - 10) + '" style="fill:#FBBF24;opacity:0.18"/>');
      out.push('<path d="' + shift(20, 0) + '" style="fill:#6B7280;opacity:0.45"/><path d="' + shift(-20, EV * GAP) + '" style="fill:#6B7280;opacity:0.16"/>');
      out.push('<path d="' + line + '" fill="none" stroke-width="2.4" style="stroke:var(--ink, #1a1a1a)"/><path d="' + up + '" fill="none" stroke-width="2.4" style="stroke:var(--ink, #1a1a1a)"/>');
      for (i = 0; i < 5; i++) {
        out.push('<circle cx="' + (X0 + 10 + 12 * i) + '" cy="' + f2(low - EV * GAP - 7) + '" r="4.6" style="' + ink("fill", BLUE) + '"/>');
        out.push('<circle cx="' + (X1 - 10 - 12 * i) + '" cy="' + f2(low - EV * m.up + 7) + '" r="4.6" stroke-width="1.8" style="fill:var(--bg, #fff);' + ink("stroke", RED) + '"/>');
      }
      y = low - EV * GAP;
      out.push('<path d="M' + (X0 + 72) + " " + f2(y) + "H" + (X1 + 14) + '" stroke-width="1" stroke-dasharray="2 3" style="stroke:var(--ink, #1a1a1a);opacity:0.6"/>');
      out.push('<path d="M' + (X1 + 10) + " " + f2(y) + "V" + f2(y - EV * m.up) + '" stroke-width="2.4" style="' + ink("stroke", BLUE) + '"/>');
      out.push('<path d="M' + (X1 + 5) + " " + f2(y - EV * m.up) + 'h10" stroke-width="2.4" style="' + ink("stroke", BLUE) + '"/>');
      out.push('<text class="lab" x="' + X0 + '" y="16">' + (vi ? "bên n" : "n-type side") + '</text><text class="lab" x="' + X1 + '" y="16" text-anchor="end">' + (vi ? "bên p" : "p-type side") + "</text>");
      out.push('<text class="lab" x="' + MID + '" y="16" text-anchor="middle">' + (vi ? "vùng trống" : "empty zone") + "</text>");
      out.push('<path d="M18 ' + (Y0 - 4) + 'V34M14 42L18 34L22 42" fill="none" stroke-width="1.4" style="stroke:var(--ink, #1a1a1a)"/><text class="lab" x="10" y="' + (Y0 + 12) + '">' + (vi ? "năng lượng" : "energy") + "</text>");
      return out.join("");
    },
  };
})());
