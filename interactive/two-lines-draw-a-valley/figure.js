/* P5, chapter 4: the reader moves the first line, and how far the second line stays below twice the first; the curve of Morse follows.
   The still picture is figs/P5/p5-04-two-lines-draw-a-valley.py. */
chbFigure("two-lines-draw-a-valley", (function () {
  var W = 420, H = 330, S = 130.2791, KJ = 0.011962657, MASS = 0.97959, REST = 127.46, X0 = 66, X1 = 396, Y0 = 112, Y1 = 280, TOP = 80000, L = 60, R = 360;
  function parts(v) {
    var w = v.one + v.gap, x = v.gap / 2, d = w * w / (4 * x), k = MASS * w * w / S / S;
    return { w: w, x: x, d: d, a: Math.sqrt(k / (2 * d * 1.986445857e-23)) * 1e-12, top: Math.ceil(w / v.gap - 1) };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = parts(v);
      return { two: 2 * v.one - v.gap, depth: p.d, energy: (p.d - p.w / 2 + p.x / 4) * KJ, rungs: p.top + 1, say: v.gap < 104 ? "deep" : v.gap > 104 ? "shallow" : v.one === 2886 ? "measured" : "moved" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = parts(v), k, r, e, s, a, b, d = "", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function X(n) { return t.f2(X0 + (X1 - X0) * (n - L) / (R - L)); }
      function Y(n) { return t.f2(Y1 - (Y1 - Y0) * n / TOP); }
      function P(n) { return t.f2(24 + 372 * n / 7000); }
      out.push('<line class="axis" x1="24" x2="396" y1="58" y2="58"/>');
      out.push('<line x1="' + P(2 * v.one) + '" x2="' + P(2 * v.one) + '" y1="22" y2="62" stroke="#6B7280" stroke-dasharray="3 3"/><text class="num" x="' + Math.min(P(2 * v.one), X1 - 64) + '" y="16" text-anchor="middle">' + (vi ? "hai lần vạch thứ nhất" : "twice the first line") + "</text>");
      out.push('<line x1="' + P(v.one) + '" x2="' + P(v.one) + '" y1="26" y2="58" stroke="#C2410C" stroke-width="3"/><line x1="' + P(m.two) + '" x2="' + P(m.two) + '" y1="38" y2="58" stroke="#C2410C" stroke-width="3"/>');
      out.push('<text class="num" x="' + P(v.one) + '" y="74" text-anchor="middle">' + t.num(v.one, 0) + '</text><text class="num" x="' + P(m.two) + '" y="74" text-anchor="middle">' + t.num(m.two, 0) + "</text>");
      out.push('<text class="lab" x="14" y="98">' + (vi ? "năng lượng, cm⁻¹" : "energy, cm⁻¹") + "</text>");
      for (k = 0; k <= 80000; k += 20000) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(k) + '" y2="' + Y(k) + '"/><text class="num" x="' + (X0 - 8) + '" y="' + t.f2(+Y(k) + 4) + '" text-anchor="end">' + t.num(k, 0) + "</text>");
      for (k = 100; k <= 300; k += 100) out.push('<line class="axis" x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y1 + '" y2="' + (Y1 + 5) + '"/><text class="num" x="' + X(k) + '" y="' + (Y1 + 19) + '" text-anchor="middle">' + k + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y1 + '" y2="' + Y1 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y1 + 40) + '" text-anchor="end">' + (vi ? "độ dài liên kết, pm" : "length of the bond, pm") + "</text>");
      for (k = 0; k <= p.top; k++) {
        e = p.w * (k + 0.5) - p.x * (k + 0.5) * (k + 0.5);
        s = Math.sqrt(e / p.d);
        if (e > TOP) break;
        a = REST - Math.log(1 + s) / p.a;
        b = s < 1 ? Math.min(R, REST - Math.log(1 - s) / p.a) : R;
        out.push('<line x1="' + X(a) + '" x2="' + X(b) + '" y1="' + Y(e) + '" y2="' + Y(e) + '" stroke="#6B7280" stroke-width="0.7"/>');
      }
      for (r = L; r <= R; r += 1) {
        e = p.d * Math.pow(1 - Math.exp(-p.a * (r - REST)), 2);
        if (e <= TOP) d += (d ? "L" : "M") + X(r) + " " + Y(e);
        else if (r > REST) break;
      }
      out.push('<path d="' + d + '" fill="none" stroke="#C2410C" stroke-width="2.5"/>');
      return out.join("");
    },
  };
})());
