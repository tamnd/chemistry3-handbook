/* M3, chapter 9: a ray in window glass meets the flat border to a clear stuff outside. See figure.yaml. The still twin is figs/M3/m3-09-ray-that-cannot-leave.py. */
chbFigure("tilt-the-ray", (function () {
  var W = 440, H = 270, N = 1.523, CX = 220, CY = 128, RAD = Math.PI / 180, SUN = "#D97706";
  function outside(v) { var s = N * Math.sin(v.angle * RAD) / v.other; return s < 1 ? Math.asin(s) / RAD : null; }
  function back(v) {
    var b = outside(v), p, q, r, s;
    if (b === null) { return 100; }
    p = Math.cos(v.angle * RAD); q = Math.cos(b * RAD);
    r = (N * p - v.other * q) / (N * p + v.other * q);
    s = (N * q - v.other * p) / (N * q + v.other * p);
    return 50 * (r * r + s * s);
  }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ray(x0, y0, x1, y1, share) {
    if (share < 0.2) { return ""; }
    var w = Math.max(1, 6 * Math.sqrt(share / 100)), a = Math.atan2(y1 - y0, x1 - x0), h = 5 + 1.6 * w, s = 'stroke="' + SUN + '" stroke-width="' + w.toFixed(1) + '"', ex = x1 - h * Math.cos(a), ey = y1 - h * Math.sin(a);
    function side(k) { return (ex + k * h * 0.5 * Math.sin(a)).toFixed(1) + " " + (ey - k * h * 0.5 * Math.cos(a)).toFixed(1); }
    return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + ex.toFixed(1) + '" y2="' + ey.toFixed(1) + '" ' + s + '/><path d="M' + side(1) + "L" + x1.toFixed(1) + " " + y1.toFixed(1) + "L" + side(-1) + 'Z" fill="' + SUN + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var edge = Math.asin(v.other / N) / RAD, d = v.angle - edge;
      return { edge: edge, back: back(v), say: v.angle === 0 ? "straight" : Math.abs(d) <= 0.5 ? "along" : d < 0 ? "leaves" : "stays" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = v.angle * RAD, L = 112, b = outside(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect x="20" y="' + CY + '" width="400" height="' + (H - CY - 14) + '" fill="#7FB6C9" fill-opacity="0.35"/>');
      if (v.other > 1.005) { out.push('<rect x="20" y="14" width="400" height="' + (CY - 14) + '" fill="#E3B23C" fill-opacity="' + (0.5 * (v.other - 1)).toFixed(2) + '"/>'); }
      out.push('<line x1="20" x2="420" y1="' + CY + '" y2="' + CY + '" stroke="#5B8FA3" stroke-width="2"/>');
      out.push('<line x1="' + CX + '" x2="' + CX + '" y1="20" y2="' + (H - 20) + '" stroke="currentColor" stroke-opacity="0.6" stroke-dasharray="5 4"/>');
      out.push(text(30, 34, (vi ? "bên ngoài, n = " : "outside, n = ") + t.num(v.other, 2), "start"), text(30, H - 24, (vi ? "thuỷ tinh, n = " : "glass, n = ") + t.num(N, 3), "start"));
      out.push('<line x1="' + (CX - L * Math.sin(a)).toFixed(1) + '" y1="' + (CY + L * Math.cos(a)).toFixed(1) + '" x2="' + CX + '" y2="' + CY + '" stroke="' + SUN + '" stroke-width="6"/>');
      out.push(ray(CX, CY, CX + L * Math.sin(a), CY + L * Math.cos(a), m.back));
      if (b !== null) { out.push(ray(CX, CY, CX + L * Math.sin(b * RAD), CY - L * Math.cos(b * RAD), 100 - m.back)); }
      if (v.angle >= 8) { out.push('<path d="M' + CX + " " + (CY + 46) + "A46 46 0 0 1 " + (CX - 46 * Math.sin(a)).toFixed(1) + " " + (CY + 46 * Math.cos(a)).toFixed(1) + '" fill="none" stroke="currentColor"/>'); }
      out.push(text(410, H - 24, (vi ? "góc " : "angle ") + t.num(v.angle, 0) + "°", "end"));
      return out.join("");
    },
  };
})());
