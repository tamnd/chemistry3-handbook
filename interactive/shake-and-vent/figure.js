/* F2, chapter 8: shake and open. The funnel turns, and each layer keeps its volume: the program looks for the height that cuts the right area. */
chbFigure("shake-and-vent", (function () {
  var W = 440, H = 300, K = 12, INK = "#1a1a1a", STEEL = "#6F7B86", WET = "#A3BED5", OIL = "#EBD3A6", MIX = "#C6D4C4", RED = "#B3472F", GOOD = "#0F6868", AIR = 101.3, VAPOUR = [58.6, 9.7];
  var SHAPE = [[0.3, 0], [0.3, 1], [0.55, 1.7], [3.25, 8.2], [3.5, 9.1], [3.45, 10], [3, 11], [2.2, 11.7], [1.3, 12.1], [0.95, 12.5], [0.95, 13.8]], MID = 7;
  /* turn in degrees, tap open, stopper on, share of the liquid */
  var TURN = [0, 125, 90, 125, 90, 125, 90, 125, 0, 0];

  function gas(p) {                       /* the pressures above the room after the first, second and third shake */
    var air = AIR, out = [], k;
    for (k = 0; k < 3; k++) { out.push(air + p - AIR); air *= AIR / (air + p); }
    return out;
  }
  function cut(p, z) {                    /* the part of a polygon that is not above the height z */
    var out = [], i, a, b, f;
    for (i = 0; i < p.length; i++) {
      a = p[i]; b = p[(i + 1) % p.length];
      if (a[1] <= z) out.push(a);
      if ((a[1] - z) * (b[1] - z) < 0) { f = (z - a[1]) / (b[1] - a[1]); out.push([a[0] + f * (b[0] - a[0]), z]); }
    }
    return out;
  }
  function area(p) {
    var s = 0, i, a, b;
    for (i = 0; i < p.length; i++) { a = p[i]; b = p[(i + 1) % p.length]; s += a[0] * b[1] - a[1] * b[0]; }
    return Math.abs(s) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.step, shake = k === 3 || k === 5 || k === 7, over = shake ? gas(VAPOUR[v.liquid - 1])[(k - 3) / 2] : 0;
      return { over: over, force: over * 1000 * Math.PI * 1e-4, say: k === 3 ? "shake1" : shake ? "shake" : k < 3 || k > 8 ? "s" + k : "vent" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = v.step, a = TURN[s - 1] * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a), shake = m.over > 0, vent = m.say === "vent" || s === 2, open = vent || s === 10;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], X0 = 138, Y0 = 138, body, i, k, y, lo, hi, z, below, part, layers, line = 'stroke="' + INK + '" stroke-width="1.6"', p, q;
      function P(u, w) { return [u * ca - (w - MID) * sa, u * sa + (w - MID) * ca]; }
      function xy(q) { return t.f2(X0 + K * q[0]) + " " + t.f2(Y0 - K * q[1]); }
      function poly(pts, how) { return '<path d="M' + pts.map(xy).join("L") + 'Z" ' + how + "/>"; }
      function open_(pts, how) { return '<path d="M' + pts.map(xy).join("L") + '" fill="none" ' + how + "/>"; }
      function on(pts, how) { return poly(pts.map(function (r) { return P(r[0], r[1]); }), how); }
      function arrow(b, e, col) {
        var dx = e[0] - b[0], dy = e[1] - b[1], n = Math.sqrt(dx * dx + dy * dy);
        dx /= n; dy /= n;
        return open_([b, [e[0] - 0.6 * dx, e[1] - 0.6 * dy]], 'stroke="' + col + '" stroke-width="2.4"') + poly([e, [e[0] - 0.9 * dx - 0.45 * dy, e[1] - 0.9 * dy + 0.45 * dx], [e[0] - 0.9 * dx + 0.45 * dy, e[1] - 0.9 * dy - 0.45 * dx]], 'fill="' + col + '"');
      }
      body = SHAPE.map(function (r) { return P(r[0], r[1]); }).concat(SHAPE.slice().reverse().map(function (r) { return P(-r[0], r[1]); }));
      layers = s < 3 || s === 9 ? [[0.22, WET], [0.3, OIL]] : s === 10 ? [[0.08, WET], [0.3, OIL]] : [[0.52, MIX]];
      if (TURN[s - 1] === 0) {            /* the ring and its stand */
        out.push(open_([[8.4, -13], [8.4, 7]], 'stroke="' + STEEL + '" stroke-width="5"') + open_([[8.4, 0.2], [2.2, 0.2]], 'stroke="' + STEEL + '" stroke-width="4"') + open_([[4, -13], [11, -13]], 'stroke="' + STEEL + '" stroke-width="5"'));
      }
      below = -99; z = 0;
      for (i = 0; i < layers.length; i++) {
        z += layers[i][0] * area(body); lo = -9; hi = 9;
        for (k = 0; k < 40; k++) { y = (lo + hi) / 2; part = cut(body, y); if (part.length > 2 && area(part) >= z) hi = y; else lo = y; }
        part = cut(body, y);
        if (below > -99) part = cut(part.map(function (r) { return [r[0], -r[1]]; }), -below).map(function (r) { return [r[0], -r[1]]; });
        out.push(poly(part, 'fill="' + layers[i][1] + '"'));
        below = y;
      }
      for (i = -1; i < 2; i += 2) out.push(open_(SHAPE.map(function (r) { return P(i * r[0], r[1]); }), line) + open_([P(0.3 * i, 0), P(0.3 * i, -4.6)], line));
      out.push(on([[-0.8, -0.5], [0.8, -0.5], [0.8, 0.5], [-0.8, 0.5]], 'fill="#C9CFD5" ' + line));
      out.push(open ? on([[-0.26, -1.5], [0.26, -1.5], [0.26, 1.5], [-0.26, 1.5]], 'fill="' + GOOD + '"') : on([[-1.9, -0.26], [1.9, -0.26], [1.9, 0.26], [-1.9, 0.26]], 'fill="' + RED + '"'));
      if (s !== 10) out.push(on([[-0.8, 13], [0.8, 13], [0.98, 13.9], [1.6, 13.9], [1.6, 14.7], [-1.6, 14.7], [-1.6, 13.9], [-0.98, 13.9]], 'fill="#C9CFD5" ' + line));
      p = P(0, 0); q = [p[0] + (TURN[s - 1] ? 0 : -2.4), p[1] + (TURN[s - 1] ? 2.7 : -0.1)];
      out.push('<text class="lab" x="' + t.f2(X0 + K * q[0]) + '" y="' + t.f2(Y0 - K * q[1] + 4) + '" text-anchor="' + (TURN[s - 1] ? "middle" : "end") + '"' + (vent ? ' dx="-30" dy="4"' : "") + ' fill="' + (open ? GOOD : RED) + '">' + (open ? (vi ? "khoá mở" : "tap open") : (vi ? "khoá đóng" : "tap shut")) + "</text>");
      if (shake) out.push(open_([[-5, -5.4], [5, -5.4]], 'stroke="' + RED + '" stroke-width="2.4"') + arrow([4, -5.4], [6, -5.4], RED) + arrow([-4, -5.4], [-6, -5.4], RED));
      if (vent) {
        p = P(0, -4.9); q = P(0, -7.6);
        out.push(arrow(p, q, GOOD) + '<text class="lab" x="' + t.f2(X0 + K * q[0]) + '" y="' + t.f2(Y0 - K * q[1] - 7) + '" text-anchor="middle">' + (vi ? "khí" : "gas") + "</text>");
      }
      if (s === 10) {
        out.push(poly([[-2.6, -13], [2.6, -13], [2.6, -11.1], [-2.6, -11.1]], 'fill="' + WET + '"') + open_([[-2.6, -8.8], [-2.6, -13], [2.6, -13], [2.6, -8.8]], line) + open_([[0, -11.6], [0, -11.1]], 'stroke="' + WET + '" stroke-width="5"'));
      }
      /* the pressure above that of the room */
      function Q(x) { return 250 - 3 * x; }
      out.push('<text class="lab" x="352" y="26" text-anchor="middle">' + (vi ? "áp suất dư, kPa" : "pressure above") + "</text>" + (vi ? "" : '<text class="lab" x="352" y="42" text-anchor="middle">the room, kPa</text>'));
      for (k = 0; k <= 60; k += 20) out.push('<line class="grid" x1="318" y1="' + Q(k) + '" x2="388" y2="' + Q(k) + '"/><text class="num" x="311" y="' + (Q(k) + 4) + '" text-anchor="end">' + k + "</text>");
      p = gas(VAPOUR[v.liquid - 1]);
      for (k = 0; k < 3; k++) {
        out.push('<rect x="' + (324 + 21 * k) + '" y="' + t.f2(Q(p[k])) + '" width="15" height="' + t.f2(3 * p[k]) + '" fill="' + RED + '" fill-opacity="' + (s === 2 * k + 3 ? 1 : s > 2 * k + 3 ? 0.3 : 0) + '"/><text class="num" x="' + (331.5 + 21 * k) + '" y="266" text-anchor="middle">' + (k + 1) + "</text>");
      }
      out.push('<line class="axis" x1="318" y1="250" x2="388" y2="250"/><text class="lab" x="352" y="284" text-anchor="middle">' + (vi ? "lần lắc" : "shake") + "</text>");
      return out.join("");
    },
  };
})());
