/* P8, chapter 12: two grains among free coils; see figure.yaml. */
chbFigure("fom-left-out-room", (function () {
  var W = 470, H = 300, R = 45, D = 18, PX = 1.8, CX = 152, CY = 138, X0 = 350, X1 = 456, Y0 = 52, Y1 = 232;
  var GRAIN = "#6B7280", COAT = "#15803D", WIN = "#F59E0B", LINE = "#C2410C";
  var r = 500, delta = 10, KT = 1.380649e-23 * 298.15, TOUCH = 3 / (4 * Math.PI * Math.pow(delta * 1e-9, 3));
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function ball(x, y, q, look) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + q + '" ' + look + "/>"; }
  function energy(h, fill) {
    var pi = fill / 100 * TOUCH * KT, d = Math.max(0, delta - h / 2) * 1e-9;
    return d > 0 && fill > 0 ? -pi * 2 * Math.PI * r * 1e-9 * d * d / KT : 0;
  }
  function X(h) { return X0 + (X1 - X0) * h / 40; }
  function Y(e) { return Y0 - (Y1 - Y0) * e / 80; }
  /* Places for the coils: the middle of the gap first, then a loose field with a little chance in it. */
  var SPOTS = [[152, 138], [152, 96], [152, 182]], seed = 7, i, j, a, b;
  function chance() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
  for (j = 0; j < 6; j++) for (i = 0; i < 8; i++) {
    a = 24 + 37 * i + 8 * (chance() - 0.5); b = 48 + 37 * j + 8 * (chance() - 0.5);
    if (Math.abs(a - 152) > 36 || Math.abs(b - 138) > 76) SPOTS.push([a, b]);
  }
  /* The order in which they come: 17 places on each time, so that few coils are spread over the field, too. */
  SPOTS = SPOTS.map(function (p, k) { return [k < 3 ? k : 3 + (k * 17) % (SPOTS.length - 3), p]; }).sort(function (p, q) { return p[0] - q[0]; }).map(function (p) { return p[1]; });
  function coil(x, y, k) {
    var s = "M" + x.toFixed(1) + " " + y.toFixed(1), n, u, q;
    for (n = 1; n < 16; n++) { u = 2.4 * n + k; q = 13 * Math.sqrt(n / 16); s += " L" + (x + q * Math.cos(u)).toFixed(1) + " " + (y + q * Math.sin(u)).toFixed(1); }
    return ball(x, y, D - 2, 'fill="' + COAT + '" fill-opacity="0.12" stroke="none"') + '<path d="' + s + '" fill="none" stroke="' + COAT + '" stroke-width="1.1" stroke-linejoin="round"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = energy(v.gap, v.fill);
      return { energy: e, say: v.fill === 0 ? "none" : v.gap >= 2 * delta ? "far" : e > -5 ? "weak" : "strong" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = R + v.gap * PX / 2, xs = [CX - s, CX + s], Q = R + D, out, h, y, path = "", n = Math.round(v.fill / 100 * SPOTS.length);
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><rect x="4" y="28" width="296" height="222" fill="#93C5FD" fill-opacity="0.25"/>';
      xs.forEach(function (x) { out += ball(x, CY, Q, 'fill="' + GRAIN + '" fill-opacity="0.16" stroke="' + GRAIN + '" stroke-width="0.8" stroke-dasharray="3 3"'); });
      if (s < Q) {
        y = Math.sqrt(Q * Q - s * s);
        out += '<path d="M' + CX + " " + (CY - y).toFixed(1) + " A" + Q + " " + Q + " 0 0 1 " + CX + " " + (CY + y).toFixed(1) + " A" + Q + " " + Q + " 0 0 1 " + CX + " " + (CY - y).toFixed(1) + ' Z" fill="' + WIN + '" fill-opacity="0.75"/>';
      }
      xs.forEach(function (x) { out += ball(x, CY, R, 'fill="' + GRAIN + '" fill-opacity="0.7" stroke="currentColor" stroke-width="1"'); });
      SPOTS.slice(0, n).forEach(function (p, k) {
        if (Math.hypot(p[0] - xs[0], p[1] - CY) >= Q && Math.hypot(p[0] - xs[1], p[1] - CY) >= Q) out += coil(p[0], p[1], k);
      });
      out += text(CX, 18, vi ? "khe " + t.num(v.gap, 0) + " nm" : "gap " + t.num(v.gap, 0) + " nm");
      out += text(CX, 268, vi ? "hình vẽ: các cuộn được vẽ quá to" : "a drawing: the coils are far too large") + text(CX, 286, vi ? "vàng: chỗ mà các cuộn được thêm" : "orange: the room that the coils win");
      out += line(X0, Y0, X1, Y0) + line(X0, Y0, X0, Y1) + text(W - 6, 18, vi ? "năng lượng, kT" : "energy, kT", "end") + text((X0 + X1) / 2, 268, vi ? "khe, nm" : "gap, nm");
      [0, 20, 40].forEach(function (q) { out += line(X(q), Y0, X(q), Y0 - 4) + text(X(q), Y0 - 8, String(q)); });
      [0, -20, -40, -60, -80].forEach(function (q) { out += line(X0 - 4, Y(q), X0, Y(q)) + text(X0 - 7, Y(q) + 4, q ? "−" + -q : "0", "end"); });
      for (h = 0; h <= 40; h += 0.5) path += (h ? " L" : "M") + X(h).toFixed(1) + " " + Y(energy(h, v.fill)).toFixed(1);
      out += '<path d="' + path + '" fill="none" stroke="' + LINE + '" stroke-width="2.2"/>';
      return out + ball(X(v.gap), Y(m.energy), 5.5, 'fill="#FFFFFF" stroke="' + LINE + '" stroke-width="2.6"');
    },
  };
})());
