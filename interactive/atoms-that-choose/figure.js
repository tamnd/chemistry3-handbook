/* I1, chapter 9: four atoms of one element as two pairs or as one tetrahedron, in kJ for four moles of atoms. See figure.yaml. */
chbFigure("atoms-that-choose", (function () {
  var W = 440, H = 312, TOP = 46, K = 0.0855, STICK = "#6B7280", BLUE = "#1D4ED8";
  var ITEM = [null, { s: "N", triple: 945.408, single: 158.264, fill: "#0353C9" }, { s: "P", triple: 484.926, single: 199.939, fill: "#FFA621" }, { s: "As", triple: 382.836, single: 177.681, fill: "#D9CDA9" }];

  function text(c, x, y, s, anchor, more) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>"; }
  function ball(x, y, r, fill, pale) { return '<circle class="atom" cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + fill + '"' + (pale ? ' fill-opacity="0.4" stroke-dasharray="3 2"' : "") + "/>"; }
  function stick(x1, y1, x2, y2, pale) { return '<path fill="none" stroke="' + STICK + '" stroke-width="2"' + (pale ? ' stroke-dasharray="3 2"' : "") + ' d="M' + x1 + " " + y1 + "L" + x2 + " " + y2 + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = ITEM[v.element], pairs = 2 * e.triple, cage = 6 * (e.single + v.change), first = 6 * e.single > pairs, now = cage > pairs;
      return { pairs: pairs, cage: cage, gap: Math.abs(pairs - cage), say: now !== first ? (now ? "cage" : "pairs") : v.change ? "same" : ["", "nitrogen", "phosphorus", "arsenic"][v.element] };
    },
    draw: function (v, m, t) {
      var e = ITEM[v.element], vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var y = [m.pairs, m.cage].map(function (q) { return +(TOP + K * q).toFixed(2); }), better = m.cage > m.pairs ? 1 : 0, pale = v.element === 1 || v.change !== 0, k, i, j, at;
      out.push('<path class="line" d="M30 ' + TOP + 'H410"/>');
      for (k = 0; k < 4; k++) out.push(ball(175 + 30 * k, TOP - 13, 9, e.fill));
      out.push(text("lab", 30, TOP - 9, vi ? "bốn nguyên tử tự do" : "four free atoms", "start"), text("lab", 410, TOP - 9, "kJ", "end"));
      [40, 260].forEach(function (x, n) {
        var win = n === better, w = win ? 3.2 : 1.3, a = x + 28;
        out.push('<path class="line" style="stroke-width:' + w + '" d="M' + x + " " + y[n] + "h140" + '"/>');
        out.push('<path fill="none" stroke="' + BLUE + '" stroke-width="' + (win ? 2.6 : 1.4) + '" d="M' + a + " " + TOP + "V" + t.f2(y[n] - 7) + '"/><path fill="' + BLUE + '" d="M' + (a - 5) + " " + t.f2(y[n] - 9) + "h10l-5 8Z" + '"/>');
        out.push(text("lab", a + 8, t.f2((TOP + y[n]) / 2 + 4), t.num(n ? m.cage : m.pairs, 0), "start", ' style="font-size:13px"'));
        out.push(text("lab", x + 96, t.f2(y[n] - 7), n ? (vi ? "một tứ diện" : "one tetrahedron") : (vi ? "hai đôi" : "two pairs")));
      });
      [82, 132].forEach(function (x) {
        for (k = -1; k < 2; k++) out.push(stick(x - 14, t.f2(y[0] + 24 + 4 * k), x + 14, t.f2(y[0] + 24 + 4 * k)));
        out.push(ball(x - 13, t.f2(y[0] + 24), 9, e.fill), ball(x + 13, t.f2(y[0] + 24), 9, e.fill));
      });
      at = [[330, y[1] + 14], [304, y[1] + 44], [356, y[1] + 44], [336, y[1] + 34]];
      for (i = 0; i < 4; i++) for (j = 0; j < i; j++) out.push(stick(at[j][0], t.f2(at[j][1]), at[i][0], t.f2(at[i][1]), pale));
      at.forEach(function (p) { out.push('<circle class="bg" cx="' + p[0] + '" cy="' + t.f2(p[1]) + '" r="8"/>', ball(p[0], t.f2(p[1]), 8, e.fill, pale)); });
      if (pale) out.push(text("num", 370, t.f2(y[1] + 30), v.change ? (vi ? "bịa ra" : "invented") : (vi ? "ước tính" : "an estimate"), "start"));
      // the gap between the two levels
      out.push('<path class="ref" d="M180 ' + y[0] + "H232M208 " + y[1] + 'H260"/>');
      if (m.gap > 60) out.push('<path fill="none" stroke="#0F6868" stroke-width="1.8" d="M220 ' + y[0] + "V" + y[1] + '"/>' + text("lab", 214, t.f2((y[0] + y[1]) / 2 + 4), t.num(m.gap, 0), "end"));
      return out.join("");
    },
  };
})());
