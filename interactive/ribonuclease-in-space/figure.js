/* B1, chapter 5: the path of ribonuclease (7RSA) with its four bridges and the two histidines that cut, in Å from the middle of the smallest ball around it.
   See figure.yaml. */
chbFigure("ribonuclease-in-space", (function () {
  var S = chbSpace, W = 440, H = 400, SCALE = 8.8;
  function read(s) { return s.split("; ").map(function (a) { return a.split(" ").map(Number); }); }
  // the α carbons of the 124 residues
  var CA = read(
    "-10.1 9.1 -10.2; -8.4 8.7 -6.9; -5.2 10.7 -6.5; -1.9 9.0 -5.6; -1.9 10.9 -2.3; -5.4 9.7 -1.5; -4.5 6.1 -2.4; -1.5 6.3 0.0; -3.8 7.3 2.8; " +
    "-6.2 4.5 2.0; -3.6 1.8 1.7; -1.2 2.8 4.5; -2.6 5.1 7.2; -4.3 4.0 10.3; -4.2 7.0 12.8; -7.2 5.5 14.7; -5.2 2.9 16.5; -1.8 3.0 18.2; -0.9 -0.6 17.1; " +
    "-2.7 -3.8 15.8; -4.7 -5.2 18.8; -5.2 -8.8 17.5; -4.2 -11.4 15.0; -7.2 -10.4 12.8; -6.1 -6.8 12.2; -4.6 -7.4 8.8; -7.5 -9.5 7.6; -10.0 -6.8 8.7; " +
    "-8.1 -3.9 7.3; -6.9 -5.3 4.0; -10.6 -6.0 3.3; -12.0 -2.7 4.6; -9.6 -0.6 2.7; -10.5 -2.4 -0.6; -7.0 -3.9 -1.0; -8.4 -7.3 -1.8; -11.1 -6.3 -4.3; " +
    "-9.4 -7.6 -7.5; -6.8 -9.9 -6.0; -5.0 -10.6 -2.7; -2.3 -7.9 -2.4; 0.6 -9.9 -1.1; 2.1 -7.5 1.4; 1.1 -4.2 2.9; 2.2 -1.9 5.8; -0.1 0.3 7.9; 1.3 3.3 9.8; " +
    "-0.2 4.2 13.2; 0.7 7.8 13.4; -0.9 11.2 12.6; -1.1 11.9 8.9; 0.8 15.2 9.5; 3.7 13.3 11.0; 3.8 11.0 8.0; 3.5 13.9 5.5; 6.4 15.5 7.3; 8.7 12.7 6.2; " +
    "8.8 14.4 2.8; 11.1 17.0 4.4; 13.3 14.5 6.2; 16.3 12.4 5.1; 16.5 12.1 1.3; 17.5 8.5 0.2; 17.3 6.5 -2.9; 14.2 4.3 -3.2; 14.7 0.5 -3.6; 14.2 0.9 -7.4; " +
    "16.8 3.7 -7.6; 14.5 6.8 -7.8; 15.7 9.7 -5.7; 12.4 11.1 -4.4; 12.4 8.8 -1.4; 12.7 10.0 2.2; 13.5 8.2 5.5; 11.8 9.3 8.7; 14.2 10.6 11.4; 12.1 8.8 14.1; " +
    "10.8 5.2 14.3; 7.1 4.9 13.9; 4.5 2.3 15.0; 3.7 0.1 12.0; 1.8 -3.1 11.3; 3.2 -5.5 8.6; 0.6 -7.6 6.8; 1.8 -10.7 4.8; -0.3 -13.2 2.9; -0.4 -16.6 4.6; " +
    "-0.2 -20.0 2.9; -3.9 -20.5 3.3; -4.8 -17.2 1.5; -7.1 -17.9 -1.5; -9.0 -15.2 -3.4; -11.6 -13.9 -2.5; -10.7 -15.2 1.0; -7.4 -13.3 1.4; -5.6 -14.2 4.6; " +
    "-2.8 -12.4 6.3; -0.3 -12.6 9.2; -0.2 -9.5 11.3; 3.2 -8.4 12.8; 3.7 -5.3 15.0; 6.9 -3.3 14.7; 8.5 0.1 15.4; 10.7 1.1 12.6; 11.8 4.1 10.4; 9.7 4.4 7.3; " +
    "10.8 5.2 3.7; 8.3 6.9 1.4; 8.3 8.4 -2.1; 7.0 11.9 -2.4; 5.5 14.0 -5.2; 3.5 17.1 -6.1; 2.6 20.4 -4.6; 2.0 20.2 -1.7; 4.8 17.6 -1.6; 3.3 14.5 0.0; " +
    "3.8 10.7 0.2; 2.6 8.7 -2.7; 4.3 5.3 -2.2; 5.5 3.3 0.8; 8.9 2.0 -0.1; 10.2 0.2 3.0; 10.5 0.0 6.8; 14.1 -0.1 8.2");
  // for each bridge the two places in the chain, and then CB, SG, SG, CB
  var BRIDGES = [
    [[58, 110], read("7.62 14.80 1.96; 6.59 13.45 1.46; 7.65 12.22 0.33; 7.59 12.96 -1.35")],
    [[65, 72], read("13.01 4.55 -4.14; 12.30 6.22 -4.01; 11.61 6.25 -2.16; 12.81 7.41 -1.33")],
    [[26, 84], read("-3.31 -8.12 8.45; -1.85 -7.21 9.00; -1.50 -5.94 7.49; -0.65 -6.94 6.23")],
    [[40, 95], read("-4.82 -11.87 -2.04; -6.25 -12.98 -1.95; -7.57 -11.82 -0.96; -7.16 -11.97 0.80")]
  ];
  // for each histidine its place, and then CB, CG, ND1, CE1, NE2, CD2
  var RINGS = [
    [12, read("0.14 3.33 3.92; 0.62 2.62 2.68; 1.01 1.29 2.77; 1.32 0.94 1.52; 1.17 1.95 0.68; 0.72 3.03 1.39")],
    [119, read("5.16 5.12 -3.40; 6.04 3.95 -3.44; 5.59 2.71 -3.81; 6.63 1.89 -3.73; 7.75 2.58 -3.33; 7.39 3.88 -3.14")]
  ];
  // a smooth way through the places p, n steps for each residue
  function smooth(p, n) {
    var out = [], i, k, j, t, a, b, c, d;
    for (i = 0; i + 1 < p.length; i++) {
      a = p[Math.max(i - 1, 0)]; b = p[i]; c = p[i + 1]; d = p[Math.min(i + 2, p.length - 1)];
      for (k = 0; k < n; k++) {
        t = k / n;
        out.push([0, 1, 2].map(function (j) {
          return 0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t * t * t);
        }));
      }
    }
    return out.concat([p[p.length - 1]]);
  }
  var WAY = smooth(CA, 4), NEAR = near();
  function dist(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  // the two nitrogen atoms, one of each ring, that are nearest to each other
  function near() {
    var best = null, a = RINGS[0][1], b = RINGS[1][1];
    [2, 4].forEach(function (i) { [2, 4].forEach(function (j) { if (!best || dist(a[i], b[j]) < dist(best[0], best[1])) best = [a[i], b[j]]; }); });
    return best;
  }
  function mix(k) { return "rgb(" + [15, 104, 104].map(function (c) { return Math.round(255 - k * (255 - c)); }).join(",") + ")"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var b = v.pair ? BRIDGES[v.pair - 1] : null;
      return { apart: b ? b[0][1] - b[0][0] : RINGS[1][0] - RINGS[0][0], far: b ? dist(b[1][1], b[1][2]) : dist(NEAR[0], NEAR[1]), say: b ? (b[0][1] - b[0][0] < 10 ? "short" : "bridge") : "rings" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, parts = [], vi = t.lang === "vi", p, low, high, tags, used = [];
      function on(q) { return S.place(q, o, true); }
      function path(q, ink, wide, shut) {
        return '<path fill="none" stroke-linejoin="round" stroke-linecap="round" stroke="' + ink + '" stroke-width="' + wide + '" d="M' + q.map(function (r) { return t.f2(r.x) + " " + t.f2(r.y); }).join("L") + (shut ? "Z" : "") + '"/>';
      }
      function deep(q) { return q.reduce(function (s, r) { return s + r.z; }, 0) / q.length; }
      p = WAY.map(on);
      low = Math.min.apply(null, p.map(function (q) { return q.z; }));
      high = Math.max.apply(null, p.map(function (q) { return q.z; }));
      p.slice(1).forEach(function (b, k) {
        var a = p[k], z = (a.z + b.z) / 2, s = (z - low) / (high - low);
        parts.push({ z: z, svg: S.line([a.x, a.y], [b.x, b.y], "bg", t.f2).replace("/>", ' style="stroke:var(--paper, #fff);stroke-width:' + t.f2(6 + 3 * s) + '"/>') +
          path(p.slice(Math.max(k - 1, 0), k + 3), mix(0.4 + 0.6 * s), t.f2(3.4 + 2.6 * s)) });
      });
      BRIDGES.forEach(function (b, k) {
        var q = [CA[b[0][0] - 1]].concat(b[1], [CA[b[0][1] - 1]]).map(on), lit = v.pair === k + 1;
        parts.push({ z: deep(q) + 3, svg: path(q, "#854D0E", lit ? 8 : 5) + path(q, lit ? "#FACC15" : "#EAB308", lit ? 5.4 : 3) + [2, 3].map(function (i) {
          return '<circle cx="' + t.f2(q[i].x) + '" cy="' + t.f2(q[i].y) + '" r="' + (lit ? 7 : 5) + '" fill="#F9E370" stroke="#854D0E" stroke-width="1.2"/>';
        }).join("") });
      });
      RINGS.forEach(function (r) {
        var q = r[1].map(on), ink = v.pair ? "#7C9BE8" : "#1D4ED8";
        parts.push({ z: deep(q) + 5, svg: path([on(CA[r[0] - 1]), q[0], q[1]], ink, 3.4) + path(q.slice(1), ink, 3.4, true) });
      });
      // the numbers of the chosen pair stand outside, away from each other
      tags = v.pair ? BRIDGES[v.pair - 1][0].map(function (n) { return [CA[n - 1], n]; }) : RINGS.map(function (r) { return [r[1][3], "His " + r[0]]; });
      p = tags.map(function (g) { return on(g[0]); });
      tags = tags.map(function (g, k) {
        var a = p[k], b = p[1 - k], n = Math.hypot(a.x - b.x, a.y - b.y), ux = n > 1 ? (a.x - b.x) / n : 2 * k - 1, uy = n > 1 ? (a.y - b.y) / n : 0;
        var q = [Math.max(28, Math.min(W - 28, a.x + 24 * ux)), Math.max(18, Math.min(H - 10, a.y + 18 * uy + 5))];
        used.push(q);
        return '<text class="lab" style="font-size:14px;font-weight:700" text-anchor="middle" x="' + t.f2(q[0]) + '" y="' + t.f2(q[1]) + '">' + g[1] + "</text>";
      }).concat([[CA[0], vi ? "đầu amino" : "amino end"], [CA[CA.length - 1], vi ? "đầu acid" : "acid end"]].map(function (e) {
        var q = on(e[0]), left = q.x < W / 2, x = left ? Math.max(62, q.x - 7) : Math.min(W - 62, q.x + 7), y = Math.max(14, Math.min(H - 8, q.y)), k, step = y < H / 2 ? 9 : -9;
        // a name that would lie on another one goes down or up
        for (k = 0; k < 9 && used.some(function (u) { return Math.abs(u[1] - y) < 14 && Math.abs(u[0] - x - (left ? -28 : 28)) < 54; }); k++) y += step;
        used.push([x + (left ? -28 : 28), y]);
        return '<text class="lab" text-anchor="' + (left ? "end" : "start") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + e[1] + "</text>";
      }));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) + tags.join("");
    }
  };
})());
