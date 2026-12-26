/* P5, chapter 5: the calculated band of H35Cl from v = 0 to v = 1 at a temperature, for a fixed number of molecules in v = 0. The height of a line is the crowd of its lower level times the
   share of the directions times its place, as `band` in figs/P5/_p5_numbers.py. The pale steps are the band at 298 K. */
chbFigure("warm-the-band", (function () {
  var W = 420, H = 292, X0 = 14, X1 = 408, Y0 = 238, YT = 62, A = 2200, Z = 3300, TOP = 60, BLUE = "#1D4ED8", BROWN = "#9A3412", RED = "#BE123C";
  var O = 2885.98, B0 = 10.4405, B1 = 10.1371, D = 5.272e-4, KB = 0.695034800;

  function level(b, j) { var x = j * (j + 1); return b * x - D * x * x; }
  function band(kelvin) {
    var h = KB * kelvin, sum = 0, j, n, p, g = { r: [], p: [], tr: 0, tp: 1 };
    for (j = 0; j < TOP; j++) sum += (2 * j + 1) * Math.exp(-level(B0, j) / h);
    for (j = 0; j < TOP; j++) {
      n = Math.exp(-level(B0, j) / h) / sum;
      p = O + level(B1, j + 1) - level(B0, j);
      g.r.push([p, n * (j + 1) * p]);
      p = j ? O + level(B1, j - 1) - level(B0, j) : O;
      g.p.push([p, n * j * p]);
      if (g.r[j][1] > g.r[g.tr][1]) g.tr = j;
      if (j && g.p[j][1] > g.p[g.tp][1]) g.tp = j;
    }
    return g;
  }
  var ROOM = band(298), UNIT = ROOM.r[ROOM.tr][1], COLD = band(100), HIGH = COLD.r[COLD.tr][1] / UNIT;
  function X(p) { return X0 + (X1 - X0) * (p - A) / (Z - A); }
  function Y(s) { return Y0 - (Y0 - YT) * s / UNIT / HIGH; }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = band(v.k);
      return { apart: g.r[g.tr][0] - g.p[g.tp][0], tooth: g.tr, high: 100 * g.r[g.tr][1] / UNIT, far: 100 * g.r[8][1] / g.r[g.tr][1], say: v.k < 200 ? "cold" : v.k <= 400 ? "room" : v.k <= 1200 ? "hot" : "flame" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = band(v.k), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], j, p, a, b, y;
      for (j = 0; j < 14; j++) {
        out.push('<path stroke="#6B7280" stroke-opacity="0.35" stroke-width="4.5" d="M' + t.f2(X(ROOM.r[j][0])) + " " + Y0 + "V" + t.f2(Y(ROOM.r[j][1])) + (j ? "M" + t.f2(X(ROOM.p[j][0])) + " " + Y0 + "V" + t.f2(Y(ROOM.p[j][1])) : "") + '"/>');
      }
      for (j = 0; j < 40; j++) {
        a = g.r[j]; b = g.p[j];
        if (a[0] < Z && Y0 - Y(a[1]) > 0.3 && (j === 0 || a[0] > g.r[j - 1][0])) out.push('<path stroke="' + BLUE + '" stroke-width="2" d="M' + t.f2(X(a[0])) + " " + Y0 + "V" + t.f2(Y(a[1])) + '"/>');
        if (j && b[0] > A && Y0 - Y(b[1]) > 0.3) out.push('<path stroke="' + BROWN + '" stroke-width="2" stroke-dasharray="3 1.6" d="M' + t.f2(X(b[0])) + " " + Y0 + "V" + t.f2(Y(b[1])) + '"/>');
      }
      a = X(g.p[g.tp][0]); b = X(g.r[g.tr][0]); y = Y(Math.max(UNIT, g.r[g.tr][1])) - 8;
      out.push('<path fill="none" stroke="' + RED + '" stroke-width="1.5" d="M' + t.f2(a) + " " + t.f2(y) + "H" + t.f2(b) + "M" + t.f2(a) + " " + t.f2(y - 4) + "v8M" + t.f2(b) + " " + t.f2(y - 4) + 'v8"/>');
      out.push(text("lab", (a + b) / 2, y - 7, t.num(m.apart, 0) + " cm⁻¹", "middle", ' style="fill:' + RED + '"'));
      out.push('<path class="axis" d="M' + X0 + " " + Y0 + "H" + X1 + '"/>');
      for (p = 2300; p <= 3200; p += 100) out.push('<path class="tick" d="M' + t.f2(X(p)) + " " + Y0 + 'v4"/>', p % 200 ? text("num", X(p), Y0 + 15, String(p)) : "");
      out.push(text("lab", X1, Y0 + 32, vi ? "vị trí, cm⁻¹" : "place, cm⁻¹", "end"), text("lab", X0, Y0 + 46, vi ? "cột nhạt: cùng số phân tử ở 298 K" : "pale: the same number of molecules at 298 K", "start"));
      out.push(text("lab", X0, 24, t.num(v.k, 0) + " K", "start", ' style="font-size:17px"'));
      return out.join("");
    },
  };
})());
