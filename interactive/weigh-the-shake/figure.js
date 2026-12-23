/* I1, chapter 4: the bottom of one valley, and the line of the smallest shake for a mass that the reader sets; the numbers are in
   figure.yaml. The still twin is figs/I1/i1-04-one-spring-two-masses.py. */
chbFigure("weigh-the-shake", (function () {
  var W = 420, H = 280, DEPTH = 458.0, SHAKE = 25.96, PLACE = 74.144, A = 0.019427, RED = "#BE123C", BLUE = "#1D4ED8";
  function valley(r) { var u = 1 - Math.exp(-A * (r - PLACE)); return DEPTH * u * u; }
  function edge(e, s) { return PLACE - Math.log(1 + s * Math.sqrt(e / DEPTH)) / A; }                      // s = 1 left, -1 right
  function X(r) { return 60 + (r - 56) * 9; }
  function Y(e) { return 244 - e * 5.6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var shake = SHAKE / Math.sqrt(v.mass);
      return { shake: shake, out: DEPTH - shake, say: v.mass === 1 ? "h" : v.mass === 2 ? "d" : v.mass === 3 ? "t" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", r, on = false;
      [0, 10, 20, 30].forEach(function (e) {
        out += '<line class="grid" x1="60" x2="406" y1="' + t.f2(Y(e)) + '" y2="' + t.f2(Y(e)) + '"/><text class="num" x="54" y="' + t.f2(Y(e) + 4) + '" text-anchor="end">' + e + "</text>";
      });
      [60, 70, 80, 90].forEach(function (x) { out += '<text class="num" x="' + X(x) + '" y="260" text-anchor="middle">' + x + "</text>"; });
      for (r = 56; r <= 94; r += 0.5) {
        if (valley(r) > 38) continue;
        d += (on ? "L" : "M") + t.f2(X(r)) + " " + t.f2(Y(valley(r)));
        on = true;
      }
      out += '<path d="' + d + '" fill="none" stroke="currentColor" stroke-width="2.4"/>';
      var a = X(edge(m.shake, 1)), b = X(edge(m.shake, -1)), y = Y(m.shake), c = X(PLACE), k;
      out += '<line x1="' + t.f2(a) + '" x2="' + t.f2(b) + '" y1="' + t.f2(y) + '" y2="' + t.f2(y) + '" stroke="' + RED + '" stroke-width="3"/>';
      out += '<line x1="' + t.f2(c) + '" x2="' + t.f2(c) + '" y1="' + Y(0) + '" y2="' + t.f2(y + 3) + '" stroke="' + BLUE + '" stroke-width="3"/>';
      out += '<text class="lab" x="' + t.f2(c + 8) + '" y="' + t.f2((Y(0) + y) / 2 + 5) + '">' + t.num(m.shake, 1) + "</text>";
      for (k = -1; k <= 1; k += 2) out += '<circle cx="' + t.f2(c + 24 * k) + '" cy="' + t.f2(y - 20) + '" r="13" fill="#8DB3D6" fill-opacity="' + t.f2((v.mass - 1) / 2) + '" stroke="currentColor" stroke-width="2"/>';
      out += '<text class="num" x="60" y="14">' + (vi ? "năng lượng trên đáy, kJ/mol" : "energy over the bottom, kJ/mol") + "</text>";
      return out + '<text class="num" x="406" y="275" text-anchor="end">' + (vi ? "khoảng cách, pm" : "distance, pm") + "</text>";
    },
  };
})());
