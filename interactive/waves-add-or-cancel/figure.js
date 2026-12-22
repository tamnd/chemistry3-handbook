/* P1, chapter 12: the sum and the difference of two 1s waves, their cloud and their energy; see figure.yaml. */
chbFigure("waves-add-or-cancel", (function () {
  var W = 400, H = 240, A0 = 52.917721, EH = 27.211386, MUTED = "#6B7280", UP = "#B3471B", DOWN = "#0F6868";

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function overlap(R) { return Math.exp(-R) * (1 + R + R * R / 3); }
  function energy(R, s) {
    var J = 1 / R - Math.exp(-2 * R) * (1 + 1 / R), K = Math.exp(-R) * (1 + R);
    return (1 / R - (J + s * K) / (1 + s * overlap(R))) * EH;
  }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var R = v.d / A0, s = v.sign > 0 ? 1 : -1, S = overlap(R), E = energy(R, s);
      var say = v.d >= 280 ? "far" : s < 0 ? "apart" : E > 0 ? "steep" : "bind";
      return { s: s, k: 1 / Math.sqrt(2 * (1 + s * S)), middle: (1 + s) * (1 + s) / (2 * (1 + s * S)), energy: E, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], cx = 120, y0 = 80, y1 = 205, u = 0.24;
      var col = m.s > 0 ? DOWN : UP, vi = t.lang === "vi", a = [], b = [], sum = [], area = [], i, x, p, q, w;
      for (i = -110; i <= 110; i++) {
        x = i / u;
        p = Math.exp(-Math.abs(x + v.d / 2) / A0); q = m.s * Math.exp(-Math.abs(x - v.d / 2) / A0); w = m.k * (p + q);
        a.push(t.f2(cx + i) + "," + t.f2(y0 - 48 * p)); b.push(t.f2(cx + i) + "," + t.f2(y0 - 48 * q));
        sum.push(t.f2(cx + i) + "," + t.f2(y0 - 48 * w)); area.push(t.f2(cx + i) + "," + t.f2(y1 - 62 * w * w));
      }
      [a, b].forEach(function (l) { out.push('<polyline fill="none" stroke-dasharray="4 3" stroke-width="1" stroke="' + MUTED + '" points="' + l.join(" ") + '"/>'); });
      out.push('<line class="ref" x1="10" y1="' + y0 + '" x2="230" y2="' + y0 + '"/>');
      out.push('<polyline fill="none" stroke-width="2.2" ' + mix("stroke", col) + ' points="' + sum.join(" ") + '"/>');
      out.push('<polygon fill-opacity="0.45" ' + mix("fill", col) + ' points="10,' + y1 + " " + area.join(" ") + " 230," + y1 + '"/>');
      out.push('<line class="ref" x1="10" y1="' + y1 + '" x2="230" y2="' + y1 + '"/>');
      [y0, y1].forEach(function (y) {
        [-1, 1].forEach(function (s) { out.push('<circle fill="currentColor" r="2.6" cx="' + t.f2(cx + s * u * v.d / 2) + '" cy="' + y + '"/>'); });
      });
      // the two energies against the distance, 60 to 400 pm and -3 to 9 eV
      function px(d) { return 262 + (d - 60) * 128 / 340; }
      function py(e) { return 160 - e * 15; }
      out.push('<line class="ref" x1="258" y1="' + py(0) + '" x2="394" y2="' + py(0) + '"/>');
      [1, -1].forEach(function (s) {
        var l = [], d, e;
        for (d = 60; d <= 400; d += 4) { e = energy(d / A0, s); if (e < 9) { l.push(t.f2(px(d)) + "," + t.f2(py(e))); } }
        out.push('<polyline fill="none" stroke-width="1.6" ' + mix("stroke", s > 0 ? DOWN : UP) + ' points="' + l.join(" ") + '"/>');
      });
      out.push('<circle r="4.5" ' + mix("fill", col) + ' cx="' + t.f2(px(v.d)) + '" cy="' + t.f2(py(Math.min(m.energy, 9))) + '"/>');
      out.push(text("lab", 20, 18, vi ? "sóng" : "waves", "start") + text("lab", 20, 146, vi ? "đám mây" : "cloud", "start"));
      out.push(text("lab", 326, 18, vi ? "năng lượng" : "energy") + text("lab", 326, 226, vi ? "khoảng cách" : "distance"));
      out.push(text("lab", 120, 226, vi ? "một electron, hai proton" : "one electron, two protons"));
      return out.join("");
    },
  };
})());
