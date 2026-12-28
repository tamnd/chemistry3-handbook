/* T6, chapter 5: a start on the map of temperature and conversion, and the road of the tank from there. See figure.yaml. */
chbFigure("hys-put-a-start", (function () {
  var W = 460, H = 310, L = 46, R = 420, FOOT = 250, TOP = 40, T0 = 290, T1 = 490, HOT = 418.695, SHORE = null;
  function sx(t) { return L + (R - L) * (t - T0) / (T1 - T0); }
  function sy(x) { return FOOT - (FOOT - TOP) * x; }
  function k(t) { return 0.010 * Math.exp(-80000 / 8.314 * (1 / t - 1 / 350)); }
  function slope(t, x) { var r = k(t) * (1 - x); return [(300 - t) / 100 + 120 * r, r - x / 100]; }
  function step(t, x, h) {
    var a = slope(t, x), b = slope(t + h / 2 * a[0], x + h / 2 * a[1]), c = slope(t + h / 2 * b[0], x + h / 2 * b[1]), d = slope(t + h * c[0], x + h * c[1]);
    return [t + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]), x + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])];
  }
  function run(t, x) {
    var rows = [[t, x]], top = t, p = [t, x], s = 0, h, a = p;
    while (s < 2000) {                                                        /* twenty space times, with small steps where the tank is hot */
      h = Math.min(0.5, 0.5 / k(p[0]));
      p = step(p[0], p[1], h);
      s += h;
      top = Math.max(top, p[0]);
      if (Math.abs(p[0] - a[0]) + 100 * Math.abs(p[1] - a[1]) > 0.4) { rows.push(p); a = p; }
    }
    return { rows: rows, top: top, end: p[0] };
  }
  function shore() {                                                          /* the border: from the middle state backwards */
    var x0 = 0.35432, t0 = 342.518, out = [], s, p, q, dx = 0.05 * (1 - x0) * 80000 / 8.314 / t0 / t0, side;
    for (s = -1; s < 2; s += 2) {
      p = [t0 + 0.05 * s, x0 + dx * s]; side = [p];
      while (p[1] > 0 && p[1] < 1 && side.length < 4000) {
        q = step(p[0], p[1], -0.5);
        if (q[1] < 0 || q[1] > 1) { var z = q[1] < 0 ? 0 : 1; q = [p[0] + (q[0] - p[0]) * (z - p[1]) / (q[1] - p[1]), z]; }
        side.push(q); p = q;
      }
      out = s < 0 ? side.reverse() : out.concat(side);
    }
    return out;
  }
  function path(rows, t) { return rows.map(function (p, i) { return (i ? "L" : "M") + t.f2(sx(p[0])) + " " + t.f2(sy(p[1])); }).join(""); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v.t, v.x);
      return { end: r.end, top: r.top, say: r.end < 350 ? "cold" : r.top > HOT + 5 && r.top > v.t + 5 ? "over" : "hot" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, r = run(v.t, v.x), edge, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', ink = r.end < 350 ? "#1D4ED8" : "#B91C1C", p, q, a, n, far = 0;
      SHORE = SHORE || shore();
      edge = path(SHORE, t);
      out += '<path d="' + edge + "L" + L + " " + TOP + "V" + FOOT + 'Z" style="fill:#1D4ED8;fill-opacity:.14"/>';
      out += '<path d="' + edge + "L" + R + " " + TOP + "V" + FOOT + 'Z" style="fill:#B91C1C;fill-opacity:.14"/>';
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (x) { out += '<text class="num" x="' + (L - 6) + '" y="' + t.f2(sy(x) + 4) + '" text-anchor="end">' + t.num(x, 1) + "</text>"; });
      [300, 340, 380, 420, 460].forEach(function (x) { out += '<text class="num" x="' + t.f2(sx(x)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + x + "</text>"; });
      out += '<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '" fill="none"/>';
      out += '<path d="' + edge + '" fill="none" stroke-width="1.8" style="stroke:var(--ink, #1a1a1a)"/>';
      out += '<path d="' + path(r.rows, t) + '" fill="none" stroke-width="2.6" stroke-linejoin="round" style="stroke:color-mix(in srgb, ' + ink + ' 78%, var(--ink, #1a1a1a))"/>';
      [[301.41, 0.0118], [342.52, 0.3543], [418.70, 0.9891]].forEach(function (s) { out += '<rect x="' + t.f2(sx(s[0]) - 4) + '" y="' + t.f2(sy(s[1]) - 4) + '" width="8" height="8" style="fill:var(--ink, #1a1a1a)"/>'; });
      for (i = 1; i < r.rows.length; i++) {                                   /* one head on the road, 40 units from the start */
        p = r.rows[i - 1]; q = r.rows[i];
        n = Math.hypot(sx(q[0]) - sx(p[0]), sy(q[1]) - sy(p[1]));
        far += n;
        if (far > 40 && n > 1e-6) {
          a = Math.atan2(sy(q[1]) - sy(p[1]), sx(q[0]) - sx(p[0])) * 180 / Math.PI;
          out += '<path d="M-6 -5L5 0L-6 5Z" transform="translate(' + t.f2(sx(q[0])) + " " + t.f2(sy(q[1])) + ") rotate(" + t.f2(a) + ')" style="fill:color-mix(in srgb, ' + ink + ' 78%, var(--ink, #1a1a1a))"/>';
          break;
        }
      }
      out += '<circle r="6" cx="' + t.f2(sx(v.t)) + '" cy="' + t.f2(sy(v.x)) + '" stroke-width="2.4" style="fill:var(--paper, #fff);stroke:' + ink + '"/>';
      out += '<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "độ chuyển hoá" : "conversion") + "</text>";
      out += '<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "nhiệt độ của bình, K" : "temperature of the tank, K") + "</text>";
      return out;
    }
  };
})());
