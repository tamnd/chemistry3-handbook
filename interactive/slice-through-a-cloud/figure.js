/* Q1, chapter 5: a flat cut through 3s, 3p z and 3d xz of hydrogen that moves away from the nucleus; see figure.yaml. */
chbFigure("slice-through-a-cloud", (function () {
  var S = chbSpace, W = 400, H = 300, A0 = 52.9177210544, HALF = 1200, N = 78, SIDE = 260, X0 = 20, Y0 = 20;
  var STEPS = [0.02, 0.05, 0.11, 0.22, 0.4, 0.65], BLUE = [29, 78, 216], ORANGE = [217, 95, 2];
  var STATE = [{ l: 0, m: 0, rings: [4.5 - 1.5 * Math.sqrt(3), 4.5 + 1.5 * Math.sqrt(3)], top: 0.0886, f: function () { return 1; } },
    { l: 1, m: 0, rings: [6], f: function (x, y, z) { return z; } }, { l: 2, m: 1, rings: [], f: function (x, y, z) { return x * z; } }];

  function psi(s, x, y, z) {                                    // in bohr; the factor of the angle without its number in front
    var r = Math.hypot(x, y, z);
    return r < 1e-9 ? (s.l ? 0 : S.radial(3, 0, 0)) : S.radial(3, s.l, r) * s.f(x / r, y / r, z / r);
  }
  function largest(s) {                                         // the largest size of the function in the cut through the nucleus
    var best = 0, i, r, d = s.l === 2 ? Math.SQRT1_2 : 1;
    if (s.top) return s.top;
    for (i = 1; i <= 400; i++) { r = i / 20; best = Math.max(best, Math.abs(psi(s, s.l === 2 ? d * r : 0, 0, d * r))); }
    return best;
  }
  function tint(rgb, k) {                                       // from the paper to the full colour in six steps
    return 'fill="rgb(' + rgb.join(",") + ')" fill-opacity="' + [0.14, 0.28, 0.44, 0.6, 0.78, 1][k] + '"';
  }
  function rings(v) {
    var y = v.away / A0;
    return STATE[v.state - 1].rings.filter(function (r) { return r > y + 1e-9; }).map(function (r) { return A0 * Math.sqrt(r * r - y * y); });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var on = rings(v), all = STATE[v.state - 1].rings.length;
      return { rings: on.length, wide: on.length ? on[on.length - 1] : 0, say: !all ? "lines" : on.length === all ? "all" : on.length ? "one-left" : "gone" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = STATE[v.state - 1], y = v.away / A0, h = 2 * HALF / N / A0, px = SIDE / N, top = largest(s), out, i, j, old, from, key, val, k, mid = [X0 + SIDE / 2, Y0 + SIDE / 2], bar = 500 / (2 * HALF) * SIDE;
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><g shape-rendering="crispEdges">';
      for (i = 0; i < N; i++) {
        old = 0;
        from = 0;
        for (j = 0; j <= N; j++) {
          key = 0;
          if (j < N) {
            val = psi(s, (j + 0.5) * h - HALF / A0, y, HALF / A0 - (i + 0.5) * h) / top;
            for (k = 0; k < STEPS.length; k++) if (Math.abs(val) > STEPS[k]) key = val > 0 ? k + 1 : -k - 1;
          }
          if (key !== old) {
            if (old) out += "<rect " + tint(old > 0 ? BLUE : ORANGE, Math.abs(old) - 1) + ' x="' + t.f2(X0 + from * px) + '" y="' + t.f2(Y0 + i * px) + '" width="' + t.f2((j - from) * px) + '" height="' + t.f2(px) + '"/>';
            old = key;
            from = j;
          }
        }
      }
      out += '</g><rect class="box" x="' + X0 + '" y="' + Y0 + '" width="' + SIDE + '" height="' + SIDE + '"/>';
      if (s.l > 0) out += S.line([X0, mid[1]], [X0 + SIDE, mid[1]], "ref", t.f2);
      if (s.l > 1) out += S.line([mid[0], Y0], [mid[0], Y0 + SIDE], "ref", t.f2);
      out += rings(v).map(function (r) { return '<circle class="ref" cx="' + mid[0] + '" cy="' + mid[1] + '" r="' + t.f2(r / (2 * HALF) * SIDE) + '"/>'; }).join("");
      out += '<text class="lab" x="300" y="34" style="font-size:15px">' + ["3s", '3p<tspan dy="4" style="font-size:10px">z</tspan>', '3d<tspan dy="4" style="font-size:10px">xz</tspan>'][v.state - 1] + "</text>";
      // the atom from above: a circle for the cloud, and the cut as a line that moves away from the nucleus
      out += '<circle class="muted" cx="340" cy="140" r="' + t.f2(600 / 25) + '"/><circle class="muted" cx="340" cy="140" r="' + t.f2(1200 / 25) + '"/><circle class="fill-ink" cx="340" cy="140" r="2.4"/>' +
        '<line stroke="#1D4ED8" style="stroke:color-mix(in srgb, #1D4ED8 78%, var(--ink, #1a1a1a))" stroke-width="2.4" x1="292" x2="388" y1="' + t.f2(140 + v.away / 25) + '" y2="' + t.f2(140 + v.away / 25) + '"/>';
      out += '<text class="num" x="340" y="80" text-anchor="middle">' + (vi ? "vết cắt nhìn từ trên" : "the cut from above") + "</text>";
      out += '<text class="num" x="340" y="207" text-anchor="middle">' + (vi ? "vòng 600 và 1200 pm" : "rings: 600, 1200 pm") + "</text>";
      return out + '<line class="line" x1="' + t.f2(340 - bar / 2) + '" x2="' + t.f2(340 + bar / 2) + '" y1="250" y2="250"/><text class="num" x="340" y="268" text-anchor="middle">500 pm</text>';
    },
  };
})());
