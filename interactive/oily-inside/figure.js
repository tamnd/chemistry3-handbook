/* B1, chapter 5: the path of ubiquitin (1UBQ) and its innermost side chains, which come one after another from the centre outwards, in Å. See figure.yaml. */
chbFigure("oily-inside", (function () {
  var S = chbSpace, W = 440, H = 400, SCALE = 9.7;
  function read(s) { return s.split("; ").map(function (a) { return a.split(" ").map(Number); }); }
  // the α carbons of the 76 residues
  var CA = read(
    "-6.9 -6.4 -15.9; -6.4 -2.8 -14.9; -7.0 -1.8 -11.3; -6.4 1.6 -9.6; -4.6 2.1 -6.3; -5.5 5.5 -4.6; -3.0 6.8 -2.1; -3.6 9.3 0.7; -1.8 12.1 -1.2; " +
    "-4.2 12.1 -4.1; -2.0 10.2 -6.5; -3.7 7.2 -8.1; -1.5 4.4 -9.6; -2.7 2.0 -12.3; -1.5 -1.6 -12.2; -2.0 -4.5 -14.5; -2.9 -7.6 -12.6; -4.7 -10.9 -12.8; " +
    "-7.4 -12.0 -10.3; -5.2 -15.0 -9.6; -2.4 -12.8 -8.2; -1.8 -12.8 -4.5; -1.9 -9.7 -2.4; 1.8 -10.1 -1.7; 2.4 -9.9 -5.5; 0.3 -6.8 -5.8; 2.4 -5.1 -3.1; " +
    "5.6 -6.1 -4.9; 4.3 -4.5 -8.1; 3.5 -1.3 -6.1; 7.1 -1.4 -4.7; 8.5 -1.8 -8.1; 6.6 1.1 -9.6; 6.5 3.7 -6.7; 9.1 2.4 -4.4; 7.0 1.9 -1.3; 8.2 -1.1 0.8; " +
    "5.6 -3.8 1.1; 5.8 -3.8 4.9; 4.5 -0.2 4.9; 1.5 -1.0 2.7; -2.0 -1.5 4.0; -4.5 -2.3 1.1; -8.2 -1.7 1.6; -11.1 -2.8 -0.6; -14.8 -2.7 0.3; -13.8 -2.0 3.9; " +
    "-11.7 -5.1 4.3; -7.9 -5.0 4.9; -6.4 -7.3 2.2; -4.2 -10.2 3.5; -1.0 -11.2 1.7; -1.6 -14.9 1.0; -5.1 -14.4 -0.5; -5.6 -13.7 -4.2; -7.6 -10.8 -5.7; " +
    "-10.3 -13.3 -6.8; -10.8 -14.2 -3.1; -12.1 -10.7 -2.5; -14.1 -10.5 -5.8; -12.0 -7.6 -7.1; -13.1 -7.1 -10.8; -11.6 -5.0 -13.5; -11.3 -1.3 -12.9; " +
    "-11.8 -1.6 -9.2; -10.0 0.9 -6.9; -8.1 -0.3 -3.8; -7.0 2.3 -1.1; -3.4 2.3 0.0; -2.7 3.5 3.6; 0.9 3.6 4.7; 1.9 2.3 8.1; 5.5 3.6 8.9; 7.7 1.9 11.5; " +
    "8.6 4.7 13.9; 7.2 8.0 15.2");
  // the side chains in the order of their distance from the centre: place, name, 1 for oily, and the atoms
  var INNER = [
    [43, "Leu", 1, read("-4.1 -3.2 0.0; -2.8 -2.9 -0.8; -2.5 -4.2 -1.7; -3.0 -1.7 -1.7")],
    [67, "Leu", 1, read("-6.9 -1.3 -3.8; -6.9 -2.4 -4.8; -5.8 -3.4 -4.6; -8.3 -3.1 -4.8")],
    [26, "Val", 1, read("-1.2 -6.6 -5.4; -1.5 -5.1 -5.4; -2.1 -7.4 -6.3")],
    [5, "Val", 1, read("-3.3 1.5 -6.0; -3.0 1.5 -4.5; -3.3 0.0 -6.4")],
    [30, "Ile", 1, read("2.5 -1.1 -5.0; 1.0 -1.2 -5.5; 2.7 0.3 -4.3; 0.1 -1.4 -4.2")],
    [27, "Lys", 0, read("2.5 -5.7 -1.6; 1.1 -5.4 -0.9; 1.3 -5.8 0.6; 0.0 -5.5 1.3; 0.2 -6.0 2.8")],
    [69, "Leu", 1, read("-2.3 2.4 -1.0; -0.9 2.3 -0.4; -0.7 0.9 0.1; 0.1 2.6 -1.5")],
    [50, "Leu", 1, read("-6.2 -6.9 0.8; -7.3 -6.0 0.2; -7.0 -5.8 -1.3; -8.6 -6.7 0.3")],
    [41, "Gln", 0, read("1.7 -1.6 1.3; 2.8 -1.0 0.4; 2.9 -1.7 -0.9; 1.8 -2.2 -1.4; 4.0 -1.7 -1.6")],
    [23, "Ile", 1, read("-2.7 -9.6 -1.0; -4.2 -9.8 -1.3; -2.4 -8.2 -0.4; -4.8 -8.9 -2.4")],
    [15, "Leu", 1, read("-1.7 -2.2 -10.7; -0.6 -2.4 -9.7; 0.6 -1.5 -9.8; -1.3 -2.4 -8.4")],
    [3, "Ile", 1, read("-6.9 -2.8 -10.1; -5.4 -3.1 -9.8; -7.7 -4.1 -10.5; -5.2 -3.8 -8.4")],
    [56, "Leu", 1, read("-7.1 -10.0 -7.0; -5.8 -9.2 -6.9; -5.5 -8.5 -8.2; -5.8 -8.1 -5.8")],
    [17, "Val", 1, read("-3.3 -7.3 -11.1; -2.4 -6.4 -10.4; -4.7 -6.7 -11.1")],
    [61, "Ile", 1, read("-10.6 -7.3 -6.6; -10.6 -7.0 -5.1; -9.8 -6.2 -7.4; -9.1 -6.9 -4.6")],
    [13, "Ile", 1, read("-0.2 4.0 -8.9; 0.1 2.5 -8.9; -0.1 4.5 -7.4; 1.3 2.2 -8.1")],
    [44, "Ile", 1, read("-8.6 -0.4 2.5; -7.6 -0.2 3.6; -10.0 -0.6 3.0; -7.4 -1.4 4.6")]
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
  var WAY = smooth(CA, 5);
  function mix(rgb, k) { return "rgb(" + rgb.map(function (c) { return Math.round(255 - k * (255 - c)); }).join(",") + ")"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var oily = INNER.slice(0, v.count).filter(function (r) { return r[2]; }).length;
      return { oily: oily, lot: v.count * 28 / 76, say: !v.count ? "none" : INNER[v.count - 1][2] ? (v.count === INNER.length ? "all" : "oily") : v.count === 6 ? "lysine" : "glutamine" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: SCALE }, parts = [], vi = t.lang === "vi", p, low, high, last, tags = "", q;
      function on(r) { return S.place(r, o, true); }
      p = WAY.map(on);
      low = Math.min.apply(null, p.map(function (r) { return r.z; }));
      high = Math.max.apply(null, p.map(function (r) { return r.z; }));
      p.slice(1).forEach(function (b, k) {
        var a = p[k], z = (a.z + b.z) / 2, s = (z - low) / (high - low);
        parts.push({ z: z, svg: S.line([a.x, a.y], [b.x, b.y], "bg", t.f2).replace("/>", ' style="stroke:var(--paper, #fff);stroke-width:' + t.f2(5.4 + 2.6 * s) + '"/>') +
          '<path fill="none" stroke-linejoin="round" stroke-linecap="round" stroke="' + mix([75, 85, 99], 0.45 + 0.55 * s) + '" stroke-width="' + t.f2(2.9 + 2.2 * s) + '" d="M' +
          p.slice(Math.max(k - 1, 0), k + 3).map(function (r) { return t.f2(r.x) + " " + t.f2(r.y); }).join("L") + '"/>' });
      });
      INNER.slice(0, v.count).forEach(function (r, k) {
        var rgb = r[2] ? [180, 83, 9] : r[1] === "Lys" ? [29, 78, 216] : [77, 124, 15], ink = "rgb(" + rgb.join(",") + ")", lit = k === v.count - 1;
        r[3].map(on).forEach(function (a) {
          var s = Math.max(0, Math.min(1, (a.z + 9) / 18));
          parts.push({ z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(1.45 * SCALE) + '" fill="' + mix(rgb, 0.35 + 0.35 * s) + '" stroke="' + ink + '" stroke-width="' + (lit ? 2.4 : 0.9) + '"/>' +
            '<circle cx="' + t.f2(a.x - 0.4 * SCALE) + '" cy="' + t.f2(a.y - 0.45 * SCALE) + '" r="' + t.f2(0.28 * SCALE) + '" fill="#FFFFFF"/>' });
        });
      });
      if (v.count) {
        last = INNER[v.count - 1];
        tags = '<text class="lab" style="font-size:14px;font-weight:700" x="12" y="22">' + v.count + ". " + last[1] + " " + last[0] + "</text>";
      }
      [[CA[0], vi ? "đầu amino" : "amino end"], [CA[CA.length - 1], vi ? "đầu acid" : "acid end"]].forEach(function (e) {
        q = on(e[0]);
        tags += '<text class="lab" text-anchor="' + (q.x < W / 2 ? "end" : "start") + '" x="' + t.f2(q.x < W / 2 ? Math.max(62, q.x - 7) : Math.min(W - 62, q.x + 7)) + '" y="' +
          t.f2(Math.max(40, Math.min(H - 8, q.y))) + '">' + e[1] + "</text>";
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) + tags;
    }
  };
})());
