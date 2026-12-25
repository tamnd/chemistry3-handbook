/* P5, chapter 2: the density of an equal mixture of two states of a box of 1 nm. The still picture is figs/P5/p5-02-mixture-sloshes.py. */
chbFigure("mixture-sloshes", (function () {
  var W = 420, H = 300, X0 = 40, X1 = 380, Y0 = 232, Y1 = 40, TOP = 4.2, HAND = 10.998234;
  function psi(n, x) { return Math.SQRT2 * Math.sin(n * Math.PI * x); }
  function step(a, b) { return (a + b) % 2 ? -8 * a * b / Math.pow(Math.PI * (b * b - a * a), 2) : 0; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.low, b = v.low + v.up, T = HAND / (b * b - a * a), s = step(a, b), place = 0.5 + s * Math.cos(2 * Math.PI * v.time / 100);
      return { swing: T, now: T * v.time / 100, place: place, far: Math.abs(s), say: s === 0 ? "none" : Math.abs(s) < 0.05 ? "weak" : "grip" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = v.low, b = v.low + v.up, c = Math.cos(2 * Math.PI * v.time / 100), j, x, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function X(p) { return t.f2(X0 + (X1 - X0) * p); }
      function Y(d) { return t.f2(Y0 - (Y0 - Y1) * d / TOP); }
      for (j = 0, x = "M" + X(0) + " " + Y0; j <= 160; j++) x += "L" + X(j / 160) + " " + Y((Math.pow(psi(a, j / 160), 2) + Math.pow(psi(b, j / 160), 2)) / 2 + psi(a, j / 160) * psi(b, j / 160) * c);
      out.push('<text class="lab" x="' + X0 + '" y="20">' + (vi ? "mật độ, trạng thái " : "density, states ") + a + (vi ? " và " : " and ") + b + "</text>");
      out.push('<path d="' + x + "L" + X(1) + " " + Y0 + 'Z" fill="#D5D9DE" stroke="#57606B" stroke-width="2"/>');
      out.push('<line class="grid" x1="' + X(0.5) + '" x2="' + X(0.5) + '" y1="' + Y0 + '" y2="' + Y1 + '" stroke-dasharray="5 4"/>');
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><path d="M' + X0 + " " + (Y1 - 8) + "V" + Y0 + "M" + X1 + " " + (Y1 - 8) + "V" + Y0 + '" class="axis" style="stroke-width:4" fill="none"/>');
      if (m.far > 0) out.push('<line x1="' + X(0.5 - m.far) + '" x2="' + X(0.5 + m.far) + '" y1="' + (Y0 + 19) + '" y2="' + (Y0 + 19) + '" stroke="#C2410C" stroke-width="3" opacity="0.35"/>');
      out.push('<path d="M' + X(m.place) + " " + (Y0 + 4) + "l-8 15h16z" + '" fill="#C2410C"/>');
      [0, 0.5, 1].forEach(function (p) { out.push('<text class="num" x="' + X(p) + '" y="' + (Y0 + 36) + '" text-anchor="middle">' + t.num(p, 1) + "</text>"); });
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y0 + 56) + '" text-anchor="end">' + (vi ? "vị trí, nm" : "place, nm") + '</text><text class="lab" x="' + X0 + '" y="' + (Y0 + 56) + '" style="fill:#C2410C">' + (vi ? "dấu tam giác: vị trí trung bình" : "triangle: the mean place") + "</text>");
      return out.join("");
    },
  };
})());
