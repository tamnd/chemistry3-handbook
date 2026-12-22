/* F1, chapter 3: every balanced equation of the violet flask as a point of a plane. Across is the permanganate, up the peroxide.
   The numbers follow from the column nu = s (-2, 0, -3, 1, 2, 5/2, 3) + h (0, -1, 0, 0, 0, 1/2, 1) of the text; see figure.yaml.
   The still twin is figs/F1/f1-03-plane-of-answers.py. */
chbFigure("plane-of-answers", (function () {
  var W = 420, H = 282, X0 = 46, Y0 = 214, DX = 37, DY = 11.6, TOP = 16, FAR = 6.6, FIT = "#0F6868", LOOK = "#B3471B";
  function X(x) { return X0 + DX * x; }
  function Y(y) { return Y0 - DY * y; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(more, x1, y1, x2, y2) {
    return "<line " + more + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gas = (5 * v.s + v.h) / 2;
      return { gas: gas, water: 3 * v.s + v.h, burette: 100 * v.s / v.h,
        say: v.s === 0 ? "none" : v.h < 5 * v.s ? "below" : v.h > 5 * v.s ? "above" : "on" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", s, h, x, y, k;
      for (x = 0; x <= 6; x += 2) out.push(line('class="tick"', X(x), Y0, X(x), Y0 + 4), text("num", X(x), Y0 + 16, x));
      for (y = 0; y <= TOP; y += 5) out.push(line('class="tick"', X0 - 4, Y(y), X0, Y(y)), text("num", X0 - 8, Y(y) + 3.5, y, "end"));
      out.push(line('class="axis"', X0, Y0, X(FAR), Y0), line('class="axis"', X0, Y0, X0, Y(TOP) - 8));
      out.push(text("lab", X(FAR) + 6, Y0 + 4, vi ? "KMnO₄ đi vào" : "KMnO₄ in", "start"), text("lab", X0 - 8, Y(TOP) - 14, vi ? "H₂O₂ đi vào" : "H₂O₂ in", "start"));
      out.push(line('stroke-width="2" ' + ink("stroke", FIT), X(0), Y(0), X(6.4), Y(16)));
      out.push('<text x="' + X(FAR).toFixed(1) + '" y="' + (Y(16) + 2).toFixed(1) + '" font-size="11" ' + ink("fill", FIT) + ">" + (vi ? "mỗi O₂ từ một H₂O₂" : "each O₂ is one H₂O₂") + "</text>");
      // the ray of this ratio: every point on it asks for the same volume from the burette
      if (v.s > 0) {
        k = Math.min(6.4 / (2 * v.s), TOP / v.h);
        out.push(line('stroke-width="1.2" stroke-dasharray="4 3" ' + ink("stroke", LOOK), X(0), Y(0), X(2 * v.s * k), Y(v.h * k)));
      }
      for (s = 0; s <= 3; s++) for (h = 0; h <= TOP; h++) {
        if (s + h === 0) continue;
        if ((5 * s + h) % 2 === 0) out.push('<circle fill="currentColor" cx="' + X(2 * s) + '" cy="' + Y(h).toFixed(1) + '" r="3"/>');
        else out.push('<circle fill="var(--paper, #fff)" stroke="currentColor" stroke-width="0.9" cx="' + X(2 * s) + '" cy="' + Y(h).toFixed(1) + '" r="2.4"/>');
      }
      out.push('<circle fill="none" stroke-width="2.4" ' + ink("stroke", LOOK) + ' cx="' + X(2 * v.s) + '" cy="' + Y(v.h).toFixed(1) + '" r="7"/>');
      function term(n, name) { return n === 0 ? null : (n === 1 ? "" : t.num(n, n % 1 ? 1 : 0) + " ") + name; }
      function side(list) { return list.filter(function (q) { return q; }).join(" + "); }
      out.push('<text x="' + W / 2 + '" y="' + (H - 14) + '" text-anchor="middle" font-size="12" fill="currentColor">' +
        side([term(2 * v.s, "KMnO₄"), term(v.h, "H₂O₂"), term(3 * v.s, "H₂SO₄")]) + " → " +
        side([term(v.s, "K₂SO₄"), term(2 * v.s, "MnSO₄"), term(m.gas, "O₂"), term(m.water, "H₂O")]) + "</text>");
      return out.join("");
    },
  };
})());
