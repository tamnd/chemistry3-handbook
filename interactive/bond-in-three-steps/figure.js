/* Q1, chapter 10: the free atom, share, shrink, settle, at 2 bohr; see figure.yaml. */
chbFigure("bond-in-three-steps", (function () {
  var W = 400, H = 240, EH = 27.211386, ZETA = 1.23869779, BLUE = "#1D4ED8", MUTED = "#6B7280", COLS = ["#BE123C", "#0F6868", "#374151"];
  // the exact function at 2 bohr on the line through the protons, from the middle outwards in steps of 0.1 bohr, and its energies
  var EXACT = [0.3147, 0.316, 0.3198, 0.3263, 0.3355, 0.3476, 0.3626, 0.3809, 0.4027, 0.4282, 0.4579, 0.4018, 0.3522, 0.3085, 0.2701, 0.2362, 0.2065, 0.1805, 0.1576, 0.1376, 0.12,
    0.1047, 0.0913, 0.0796, 0.0693, 0.0604, 0.0526, 0.0458, 0.0398, 0.0346, 0.0301, 0.0262, 0.0228, 0.0198, 0.0172, 0.015, 0.013, 0.0113, 0.0098, 0.0085, 0.0074];
  var EXACT_K = 0.60205826, EXACT_P = -1.20469247;

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function overlap(w) { return Math.exp(-w) * (1 + w + w * w / 3); }
  function costs(k) {
    var w = 2 * k, S = overlap(w), K = k * Math.exp(-w) * (1 + w), J = k * (1 / w - Math.exp(-2 * w) * (1 + 1 / w));
    return [(k * k / 2 + k * K - k * k * S / 2) / (1 + S), (-k - J - 2 * K) / (1 + S) + 0.5];
  }
  function atom(z, k) { return Math.sqrt(k * k * k / Math.PI) * Math.exp(-k * Math.abs(z)); }
  function shape(step, z) {
    var k = step === 1 ? 1 : ZETA;
    if (step === 0) { return atom(z + 1, 1); }
    if (step === 3) { return EXACT[Math.round(Math.abs(z) * 10)]; }
    return (atom(z + 1, k) + atom(z - 1, k)) / Math.sqrt(2 + 2 * overlap(2 * k));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = v.step === 0 ? [0.5, -1] : v.step === 3 ? [EXACT_K, EXACT_P] : costs(v.step === 1 ? 1 : ZETA);
      return { kinetic: (c[0] - 0.5) * EH, potential: (c[1] + 1) * EH, sum: (c[0] + c[1] + 0.5) * EH, say: ["free", "share", "shrink", "settle"][v.step] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", cx = 112, y0 = 190, now = [], free = [], i, z;
      for (i = -40; i <= 40; i++) {
        z = i / 10;
        now.push(t.f2(cx + 25 * z) + "," + t.f2(y0 - 230 * shape(v.step, z))); free.push(t.f2(cx + 25 * z) + "," + t.f2(y0 - 230 * shape(0, z)));
      }
      out.push('<polygon fill-opacity="0.15" ' + mix("fill", BLUE) + ' points="12,' + y0 + " " + now.join(" ") + " 212," + y0 + '"/>');
      out.push('<polyline fill="none" stroke-width="1.4" stroke-dasharray="5 3" stroke="' + MUTED + '" points="' + free.join(" ") + '"/>');
      out.push('<polyline fill="none" stroke-width="2.2" ' + mix("stroke", BLUE) + ' points="' + now.join(" ") + '"/>');
      out.push('<line class="ref" x1="12" y1="' + y0 + '" x2="212" y2="' + y0 + '"/>');
      [["A", -1], ["B", 1]].forEach(function (q) { out.push('<circle fill="currentColor" r="3.4" cx="' + (cx + 25 * q[1]) + '" cy="' + y0 + '"/>' + text(cx + 25 * q[1], y0 + 18, q[0])); });
      var names = vi ? ["động năng", "thế năng", "tổng"] : ["kinetic", "potential", "sum"], base = 100;
      out.push('<line class="ref" x1="232" y1="' + base + '" x2="394" y2="' + base + '"/>');
      [m.kinetic, m.potential, m.sum].forEach(function (e, j) {
        var h = 17 * e, x = 238 + 54 * j;
        if (Math.abs(e) > 0.005) { out.push('<rect fill-opacity="0.6" ' + mix("fill", COLS[j]) + ' x="' + x + '" width="40" y="' + t.f2(h > 0 ? base - h : base) + '" height="' + t.f2(Math.abs(h)) + '"/>'); }
        out.push(text(x + 20, 214, names[j]));
      });
      out.push(text(cx, 22, (vi ? ["nguyên tử tự do", "1 chia chung", "2 co lại", "3 ổn định"] : ["free atom", "1 share", "2 shrink", "3 settle"])[v.step]));
      out.push(text(313, 22, vi ? "so với nguyên tử tự do" : "against the free atom"));
      return out.join("");
    },
  };
})());
