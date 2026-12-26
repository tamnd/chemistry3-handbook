/* B3, chapter 4: the shares of heavy, half heavy and light DNA after g generations. The heavy share is 2^(1-g) - 1 up to g = 1; from there on the middle share is 2^(1-g).
   The still twin is figs/B3/b3-04-slide-the-doublings.py. */
chbFigure("slide-the-doublings", (function () {
  var W = 440, H = 290, X0 = 48, Y0 = 236, GW = 250, GH = 180, INK = ["#1E3A8A", "#0F6868", "#B45309"], TUBE = 345;
  function shares(g) { var x = Math.pow(2, 1 - g); return g < 1 ? [x - 1, 2 - x, 0] : [0, x, 1 - x]; }
  function X(g) { return X0 + GW * g / 5; }
  function Y(s) { return Y0 - GH * s; }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(v.g);
      return { h: 100 * s[0], m: 100 * s[1], l: 100 * s[2], say: v.g === 0 ? "start" : v.g < 1 ? "first" : v.g === 1 ? "one" : v.g < 4 ? "later" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", now = shares(v.g), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = 0; k <= 4; k++) out += '<line class="grid" x1="' + X0 + '" x2="' + (X0 + GW) + '" y1="' + Y(k / 4) + '" y2="' + Y(k / 4) + '"/>' + text(X0 - 6, Y(k / 4) + 4, 25 * k, "end");
      for (k = 0; k <= 5; k++) out += text(X(k), Y0 + 17, k);
      out += '<path class="axis" fill="none" d="M' + X0 + " " + (Y0 - GH) + "V" + Y0 + "H" + (X0 + GW) + '"/>' + text(X0 + GW / 2, 276, vi ? "thế hệ" : "generations") + text(8, 24, vi ? "phần trăm DNA" : "percent of the DNA", "start");
      INK.forEach(function (ink, i) {
        var d = [];
        for (var a = 0; a <= 100; a++) d.push(X(a / 20).toFixed(1) + " " + Y(shares(a / 20)[i]).toFixed(1));
        out += '<path fill="none" stroke-width="2.6" ' + mix("stroke", ink) + ' d="M' + d.join("L") + '"/>';
      });
      out += '<line class="axis" stroke-dasharray="4 4" x1="' + X(v.g).toFixed(1) + '" x2="' + X(v.g).toFixed(1) + '" y1="' + (Y0 - GH) + '" y2="' + Y0 + '"/>';
      now.forEach(function (s, i) { out += '<circle r="5" cx="' + X(v.g).toFixed(1) + '" cy="' + Y(s).toFixed(1) + '" ' + mix("fill", INK[i]) + "/>"; });
      out += '<path class="axis" fill="none" d="M' + (TUBE - 17) + " 40V232a17 17 0 0 0 34 0V40" + '"/>';
      [[205, vi ? "nặng" : "heavy"], [150, vi ? "nửa nửa" : "half"], [95, vi ? "nhẹ" : "light"]].forEach(function (e, i) {
        if (now[i] > 0.0005) out += '<rect x="' + (TUBE - 15) + '" y="' + (e[0] - 8) + '" width="30" height="16" rx="3" ' + mix("fill", INK[i]) + ' fill-opacity="' + (0.15 + 0.85 * now[i]).toFixed(3) + '"/>';
        out += text(TUBE + 25, e[0] + 4, e[1], "start");
      });
      return out;
    },
  };
})());
