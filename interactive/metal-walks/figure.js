/* I3, chapter 8: a metal walks along a chain of six carbon atoms; see figure.yaml. */
chbFigure("metal-walks", (function () {
  var W = 460, H = 250, METAL = "#475569", HYD = "#B45309", GRAY = "#64748B", HOLE = "#0E7490";
  var C = [0, 1, 2, 3, 4, 5].map(function (i) { return [70 + 64 * i, i % 2 ? 168 : 204]; });
  var NAMES = { 1: "hex-1-ene", 3: "hex-2-ene", 5: "hex-3-ene", 7: "hex-2-ene", 9: "hex-1-ene" };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function line(p, q, w, hex, dash) {
    return '<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="5 4"' : "") +
      " " + ink("stroke", hex) + "/>";
  }
  function text(x, y, s, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (extra || "") + ">" + s + "</text>"; }
  function ball(p, r, s, hex) { return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r + '" fill="var(--paper, #fff)" stroke-width="2.4" ' + ink("stroke", hex) + "/>" + text(p[0], p[1] + 5, s); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sits = v.step % 2 === 0;
      return { hydrogens: sits ? 13 : 12, change: sits ? -2 : 0, say: sits ? "sits" : { 1: "first", 3: "second", 5: "third", 7: "mirror", 9: "last" }[v.step] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, a, b, p, d, n = Math.floor(v.step / 2);
      for (i = 0; i < 5; i++) out += line(C[i], C[i + 1], 3, GRAY);
      if (v.step % 2) {
        a = C[n]; b = C[n + 1];
        d = Math.hypot(b[0] - a[0], b[1] - a[1]);
        out += line([a[0] + 0.12 * (b[0] - a[0]) - 7 * (a[1] - b[1]) / d, a[1] + 0.12 * (b[1] - a[1]) - 7 * (b[0] - a[0]) / d],
          [b[0] - 0.12 * (b[0] - a[0]) - 7 * (a[1] - b[1]) / d, b[1] - 0.12 * (b[1] - a[1]) - 7 * (b[0] - a[0]) / d], 3, GRAY);
        p = [(a[0] + b[0]) / 2, 92];
        out += line(p, [p[0], 172], 2, GRAY, true) + line(p, [p[0] + 44, 78], 3, GRAY) + ball(p, 21, "M", METAL) + ball([p[0] + 46, 77], 13, "H", HYD);
        out += text(W / 2, 28, NAMES[v.step], ' font-weight="700"');
      } else {
        a = C[n]; p = [a[0], 92];
        out += line(p, a, 3, METAL) + ball(p, 21, "M", METAL);
        out += '<circle cx="' + (p[0] + 46) + '" cy="77" r="13" fill="none" stroke-width="2" stroke-dasharray="4 4" ' + ink("stroke", HOLE) + "/>" + text(p[0] + 46, 54, vi ? "tr\u1ed1ng" : "empty");
        out += text(W / 2, 28, (vi ? "kim lo\u1ea1i \u1edf carbon " : "metal on carbon ") + (n + 1), ' font-weight="700"');
      }
      for (i = 0; i < 6; i++) out += text(C[i][0], 238, String(i + 1));
      return out;
    },
  };
})());
