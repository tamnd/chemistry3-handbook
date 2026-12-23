/* S14, chapter 1: the energy of two hydrogen atoms against the distance of their nuclei, in eV for one pair, and a bar for
   what it still costs to part them.
   The points are calculated, from data/P1/pachucki-2010/extract/h2-curve.csv, and the smooth line through them is the same
   as in figs/S14/_s14_01.py; see figure.yaml. */
chbFigure("ball-in-the-valley", (function () {
  var W = 400, H = 262, EV = 96.48533212, MARK = "#0F6868", PULL = "#1D4ED8", PUSH = "#B3471B";
  var D = [10.58, 15.88, 21.17, 26.46, 31.75, 37.04, 42.33, 47.63, 52.92, 58.21, 63.50, 66.15, 68.79, 69.85, 70.91,
           71.97, 73.03, 73.56, 74.08, 74.61, 75.14, 76.20, 77.26, 78.32, 79.38, 82.02, 84.67, 89.96, 95.25,
           100.54, 105.83, 111.13, 116.42, 121.71, 127.00, 132.29, 137.59, 142.88, 148.17, 153.46, 158.75,
           164.04, 169.34, 174.63, 179.92, 185.21, 190.50, 195.80, 201.09, 206.38, 211.67, 222.25, 232.84,
           243.42, 254.00, 264.59, 275.17, 285.76, 296.34, 306.92, 317.51, 343.96, 370.42, 396.88, 423.34,
           449.80, 476.26, 502.72];   // pm
  var E = [8395.83, 4251.32, 2309.84, 1242.81, 604.82, 204.72, -52.66, -219.60, -326.98, -393.98, -433.04, -444.81,
           -452.50, -454.58, -456.14, -457.23, -457.87, -458.03, -458.09, -458.05, -457.92, -457.38, -456.51,
           -455.32, -453.83, -448.95, -442.62, -426.54, -407.13, -385.56, -362.67, -339.12, -315.41, -291.91,
           -268.91, -246.63, -225.25, -204.86, -185.58, -167.45, -150.51, -134.78, -120.25, -106.90, -94.72,
           -83.64, -73.64, -64.64, -56.58, -49.40, -43.03, -32.45, -24.30, -18.10, -13.43, -9.94, -7.34,
           -5.42, -4.00, -2.96, -2.19, -1.05, -0.52, -0.27, -0.15, -0.08, -0.05, -0.03];   // kJ/mol
  var X0 = 36, X1 = 312, Y0 = 232, Y1 = 78, FAR = 400, LOW = -5, TOP = 1, BAR = 352;
  var M = bends();

  /* The second slopes of the smooth curve through the points, zero at the two ends (the Thomas method). */
  function bends() {
    var n = D.length, c = [0], r = [0], m = [], i, h0, h1, b;
    for (i = 1; i < n - 1; i++) {
      h0 = D[i] - D[i - 1]; h1 = D[i + 1] - D[i];
      b = 2 * (h0 + h1) - h0 * c[i - 1];
      c[i] = h1 / b;
      r[i] = (6 * ((E[i + 1] - E[i]) / h1 - (E[i] - E[i - 1]) / h0) - h0 * r[i - 1]) / b;
    }
    m[n - 1] = 0;
    for (i = n - 2; i >= 0; i--) m[i] = i ? r[i] - c[i] * m[i + 1] : 0;
    return m;
  }
  function piece(d) {
    var i = 0;
    while (i < D.length - 2 && d > D[i + 1]) i++;
    var h = D[i + 1] - D[i];
    return { i: i, h: h, p: (D[i + 1] - d) / h, q: (d - D[i]) / h };
  }
  function energy(d) {
    var s = piece(d), i = s.i, p = s.p, q = s.q;
    return p * E[i] + q * E[i + 1] + ((p * p * p - p) * M[i] + (q * q * q - q) * M[i + 1]) * s.h * s.h / 6;
  }
  function slope(d) {
    var s = piece(d), i = s.i;
    return (E[i + 1] - E[i]) / s.h + ((1 - 3 * s.p * s.p) * M[i] + (3 * s.q * s.q - 1) * M[i + 1]) * s.h / 6;
  }
  function X(d) { return X0 + (X1 - X0) * d / FAR; }
  function Y(e) { return Y0 - (Y0 - Y1) * (e - LOW) / (TOP - LOW); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function arrow(x, y, dx, dy, hex) {
    var n = Math.hypot(dx, dy), u = dx / n, v = dy / n, k = Math.min(7, n), a = x + dx, b = y + dy;
    return '<line stroke-width="2" ' + ink("stroke", hex) + ' x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' +
      (a - u * k * 0.7).toFixed(1) + '" y2="' + (b - v * k * 0.7).toFixed(1) + '"/><path ' + ink("fill", hex) + ' d="M' + a.toFixed(1) + " " + b.toFixed(1) +
      "L" + (a - u * k - v * k * 0.5).toFixed(1) + " " + (b - v * k + u * k * 0.5).toFixed(1) +
      "L" + (a - u * k + v * k * 0.5).toFixed(1) + " " + (b - v * k - u * k * 0.5).toFixed(1) + 'Z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = energy(v.d) / EV, k = slope(v.d) / EV;                 // eV, and eV for one pm
      return { d: v.d, energy: e, part: -e, pull: k,
        say: v.d >= 320 ? "far" : Math.abs(v.d - 74) < 1.5 ? "floor" : k > 0 ? "pull" : "push" };
    },
    draw: function (v, m, t) {
      var out = [], pts = [], vi = t.lang === "vi", d, x, y, k, half, cx = (X0 + X1) / 2, cy = 34, scale = 0.55, len, hex = m.pull > 0 ? PULL : PUSH, yb;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the two atoms, with an arrow on each nucleus
      half = scale * v.d / 2;
      for (k = -1; k < 2; k += 2) {
        out.push('<circle r="' + (53 * scale).toFixed(1) + '" fill-opacity="0.22" stroke-width="0.8" fill="' + MARK + '" ' + ink("stroke", MARK) +
          ' cx="' + t.f2(cx + k * half) + '" cy="' + cy + '"/>');
      }
      len = m.say === "far" || m.say === "floor" ? 0 : Math.min(9 + 180 * Math.abs(m.pull), 42);
      for (k = -1; k < 2; k += 2) {
        if (len) out.push(arrow(cx + k * half, cy, (m.pull > 0 ? -k : k) * len, 0, hex));
        out.push('<circle class="dot" r="2.6" cx="' + t.f2(cx + k * half) + '" cy="' + cy + '"/>');
      }
      // the axes
      [0, -1, -2, -3, -4, -5].forEach(function (e) { out.push(text("num", X0 - 6, Y(e) + 3.5, t.num(e, 0), "end")); });
      [0, 100, 200, 300, 400].forEach(function (a) {
        out.push('<line class="grid" x1="' + X(a) + '" y1="' + Y0 + '" x2="' + X(a) + '" y2="' + Y(TOP) + '"/>');
        out.push(text("num", X(a), Y0 + 13, a));
      });
      out.push('<line class="ref" x1="' + X0 + '" y1="' + Y(0) + '" x2="' + (BAR + 16) + '" y2="' + Y(0) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 6) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 2) + '"/>');
      out.push(text("lab", X1 + 6, Y0 + 26, '<tspan class="it">d</tspan> (pm)', "end"));
      out.push(text("lab", 4, Y1 - 6, '<tspan class="it">E</tspan> (eV)', "start"));
      // the curve and the ball
      for (d = 30; d <= FAR; d += d < 120 ? 1 : 4) if (energy(d) / EV <= TOP) pts.push(t.f2(X(d)) + "," + t.f2(Y(energy(d) / EV)));
      out.push('<polyline fill="none" stroke-width="1.7" ' + ink("stroke", MARK) + ' points="' + pts.join(" ") + '"/>');
      x = X(v.d); y = Y(m.energy);
      out.push('<circle class="dot-a" r="4.5" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>');
      // the bar: what the hand must still put in, from the ball up to zero (or what the wall gives back, over zero)
      yb = Math.min(Y(0), y);
      out.push('<rect fill="' + PUSH + '" fill-opacity="0.25" stroke-width="1" ' + ink("stroke", PUSH) + ' x="' + (BAR - 12) + '" y="' + t.f2(yb) +
        '" width="24" height="' + t.f2(Math.abs(y - Y(0))) + '"/>');
      if (m.part > 0.6) out.push(arrow(BAR, y, 0, Y(0) - y, PUSH));
      out.push(text("lab", BAR, Y0 + 13, vi ? "để tách" : "to part"));
      out.push(text("lab", BAR, Y0 + 26, vi ? "chúng" : "them"));
      return out.join("");
    },
  };
})());
