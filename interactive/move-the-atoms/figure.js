/* Q1, chapter 10: two 1s functions, their overlap, and the energies of their sum and difference; see figure.yaml. */
chbFigure("move-the-atoms", (function () {
  var W = 400, H = 240, UP = "#1D4ED8", DOWN = "#B45309", MUTED = "#6B7280";

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function overlap(R) { return Math.exp(-R) * (1 + R + R * R / 3); }
  function energy(R, s) {
    var S = overlap(R), a = -0.5 + Math.exp(-2 * R) * (1 + 1 / R), b = S * (-0.5 + 1 / R) - Math.exp(-R) * (1 + R);
    return (a + s * b) / (1 + s * S);
  }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var R = v.d, e = energy(R, 1);
      return { overlap: overlap(R), sum: e, difference: energy(R, -1), say: e > -0.5 ? "near" : R > 2.39 && R < 2.61 ? "best" : R < 5 ? "valley" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", y0 = 190, cx = 112, u = 16, h = 130;
      var a = [], b = [], p = [], i, z, f, g, R = v.d;
      for (i = -100; i <= 100; i++) {
        z = i / u; f = Math.exp(-Math.abs(z + R / 2)); g = Math.exp(-Math.abs(z - R / 2));
        a.push(t.f2(cx + i) + "," + t.f2(y0 - h * f)); b.push(t.f2(cx + i) + "," + t.f2(y0 - h * g)); p.push(t.f2(cx + i) + "," + t.f2(y0 - h * f * g));
      }
      out.push('<polygon fill-opacity="0.35" ' + mix("fill", UP) + ' points="' + (cx - 100) + "," + y0 + " " + p.join(" ") + " " + (cx + 100) + "," + y0 + '"/>');
      [a, b].forEach(function (l) { out.push('<polyline fill="none" stroke-width="1.8" ' + mix("stroke", UP) + ' points="' + l.join(" ") + '"/>'); });
      out.push('<line class="ref" x1="12" y1="' + y0 + '" x2="212" y2="' + y0 + '"/>');
      [["A", -1], ["B", 1]].forEach(function (q) {
        var x = t.f2(cx + q[1] * u * R / 2);
        out.push('<circle fill="currentColor" r="3.4" cx="' + x + '" cy="' + y0 + '"/>' + text(x, y0 + 18, q[0]));
      });
      function px(r) { return 246 + (r - 0.6) * 18.5; }
      function py(e) { return 175 - (e + 0.6) * 170; }
      out.push('<line class="ref" stroke-dasharray="4 3" x1="244" y1="' + t.f2(py(-0.5)) + '" x2="390" y2="' + t.f2(py(-0.5)) + '"/>');
      out.push('<line class="ref" x1="244" y1="30" x2="244" y2="194"/><line class="ref" x1="244" y1="194" x2="390" y2="194"/>');
      [1, -1].forEach(function (s) {
        var l = [], r, e;
        for (r = 0.6; r <= 8.001; r += 0.05) { e = energy(r, s); if (e < 0.2) { l.push(t.f2(px(r)) + "," + t.f2(py(e))); } }
        out.push('<polyline fill="none" stroke-width="1.8" ' + (s < 0 ? 'stroke-dasharray="5 3" ' : "") + mix("stroke", s > 0 ? UP : DOWN) + ' points="' + l.join(" ") + '"/>');
        out.push('<circle r="4.5" ' + mix("fill", s > 0 ? UP : DOWN) + ' cx="' + t.f2(px(R)) + '" cy="' + t.f2(Math.max(py(s > 0 ? m.sum : m.difference), 34)) + '"/>');
      });
      out.push(text(cx, 22, vi ? "hai hàm và tích của chúng" : "two functions and their product"));
      out.push(text(318, 22, vi ? "năng lượng" : "energy") + text(318, 214, vi ? "khoảng cách" : "distance"));
      out.push('<g fill="' + MUTED + '">' + text(388, t.f2(py(-0.5) + 24), vi ? "tổng" : "sum", "end") + text(388, t.f2(py(-0.5) - 24), vi ? "hiệu" : "difference", "end") + "</g>");
      return out.join("");
    },
  };
})());
