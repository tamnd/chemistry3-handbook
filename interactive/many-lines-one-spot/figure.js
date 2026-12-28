/* P10, Chapter 13: lines of pairs in a ring, one after the other; the program looks for the place that all lines pass most closely; see figure.yaml. Seats are numbered from the right, against the clock. */
chbFigure("many-lines-one-spot", (function () {
  var P = [[13, 38], [5, 26], [7, 29], [18, 1], [6, 30], [14, 38], [11, 35], [4, 25], [11, 36], [15, 39], [11, 36], [7, 30], [13, 38], [11, 36], [4, 25], [8, 32], [2, 18], [14, 39], [6, 28], [4, 25], [11, 36], [10, 35], [10, 35], [4, 23], [6, 28], [17, 0], [13, 38], [14, 39], [7, 31], [6, 29], [9, 35], [6, 26], [14, 38], [2, 20], [3, 22], [7, 31], [15, 39], [2, 20], [6, 27], [7, 31], [14, 39], [6, 29], [7, 32], [1, 18], [4, 24], [4, 24], [6, 27], [10, 36], [6, 28], [13, 39], [8, 31], [5, 27], [2, 19], [13, 39], [8, 31], [8, 32], [9, 35], [10, 36], [12, 37], [7, 30], [2, 18], [4, 22], [4, 23], [8, 33]];
  var CX = 152, CY = 160, S = 3.1, R = 40, TX = 12, TY = 10;
  function seat(k, r) { var a = 2 * Math.PI * (k + 0.5) / 40; return [r * Math.cos(a), r * Math.sin(a)]; }
  function best(n) {
    var a = 0, b = 0, d = 0, e = 0, f = 0, k, p, q, ux, uy, l, s;
    for (k = 0; k < n; k++) {
      p = seat(P[k][0], R); q = seat(P[k][1], R);
      ux = q[0] - p[0]; uy = q[1] - p[1]; l = Math.sqrt(ux * ux + uy * uy); ux /= l; uy /= l;
      s = p[0] * ux + p[1] * uy;
      a += 1 - ux * ux; b -= ux * uy; d += 1 - uy * uy;
      e += p[0] - s * ux; f += p[1] - s * uy;
    }
    l = a * d - b * b;
    return [(e * d - b * f) / l, (a * f - b * e) / l];
  }
  return {
    view: "0 0 440 320",
    model: function (v) {
      var n = Math.round(v.n), c = best(n), off = Math.sqrt((c[0] - TX) * (c[0] - TX) + (c[1] - TY) * (c[1] - TY));
      return { right: c[0], up: c[1], miss: off, say: n < 5 ? "few" : n === 5 ? "luck" : n < 17 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.n), out = "", k, p, q, last, lit = {}, x, y;
      for (k = 0; k < n; k++) { lit[P[k][0]] = 1; lit[P[k][1]] = 1; }
      for (k = 0; k < 40; k++) {
        p = seat(k, R + 2);
        out += '<circle cx="' + t.f2(CX + S * p[0]) + '" cy="' + t.f2(CY - S * p[1]) + '" r="4.2" fill="' + (lit[k] ? "#15803D" : "#E5E7EB") + '" stroke="#6B7280" stroke-width="0.8"/>';
      }
      for (k = 0; k < n; k++) {
        p = seat(P[k][0], R); q = seat(P[k][1], R); last = k === n - 1;
        out += '<line x1="' + t.f2(CX + S * p[0]) + '" y1="' + t.f2(CY - S * p[1]) + '" x2="' + t.f2(CX + S * q[0]) + '" y2="' + t.f2(CY - S * q[1]) + '" stroke="' + (last ? "#B45309" : "#15803D") + '" stroke-width="' + (last ? 2.4 : 1) + '"' + (last ? "" : ' stroke-opacity="0.6"') + "/>";
      }
      out += '<circle cx="' + t.f2(CX + S * TX) + '" cy="' + t.f2(CY - S * TY) + '" r="8" fill="none" stroke="#BE123C" stroke-width="2"/>';
      x = CX + S * m.right; y = CY - S * m.up;
      out += '<path d="M' + t.f2(x - 5) + " " + t.f2(y) + "h10M" + t.f2(x) + " " + t.f2(y - 5) + 'v10" stroke="#111827" stroke-width="2.4" fill="none"/>';
      out += '<circle cx="318" cy="96" r="8" fill="none" stroke="#BE123C" stroke-width="2"/><text class="lab" x="334" y="100" text-anchor="start">' + (vi ? "vị trí thật" : "the true place") + "</text>";
      out += '<path d="M313 126h10M318 121v10" stroke="#111827" stroke-width="2.4" fill="none"/><text class="lab" x="334" y="130" text-anchor="start">' + (vi ? "tìm được" : "found") + "</text>";
      out += '<line x1="308" y1="156" x2="328" y2="156" stroke="#B45309" stroke-width="2.4"/><text class="lab" x="334" y="160" text-anchor="start">' + (vi ? "đường mới" : "the new line") + "</text>";
      return '<rect class="bg" x="0" y="0" width="440" height="320"/>' + out;
    },
  };
})());
