/* I2, chapter 4: two of six charges go away along one axis, and the two shelves of the octahedron become the four levels of a square. See figure.yaml. */
chbFigure("pull-two-away", (function () {
  var W = 460, H = 300, CX = 92, CY = 150, U = 44, X = 262, Y = 178, K = 66, T = 2.5421;
  var AIMS = "#7C3AED", BETWEEN = "#0F766E", CHARGE = "#1D4ED8";
  function levels(far) {
    var s = 1 / far, p = Math.pow(s, 5), q = T * Math.pow(s, 3), a = 0.542857 + 0.571429 * T + 0.057143 * p - 0.571429 * q;
    return { a: a, b: a - 1, c: 0.257143 - 0.571429 * T + 0.342857 * p + 0.571429 * q, d: -0.171429 - 0.285714 * T - 0.228571 * p + 0.285714 * q };
  }
  function two(x) { return Math.round(100 * x) / 100 + 0; }
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function line(a, b, c, d, style) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" style="' + style + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = levels(v.far);
      return { a: two(e.a), b: two(e.b), c: two(e.c), d: two(e.d), say: v.far <= 1 ? "six" : e.c > e.b ? "parts" : e.c > e.d ? "crossed" : "flat" };
    },
    draw: function (v, m, t) {
      var e = levels(v.far), z = 46 * v.far, vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(line(CX, 6, CX, H - 6, "stroke:#8A94A3;stroke-width:1"), word(CX + 14, 18, "z", "start", "font-style:italic"));
      out.push('<ellipse cx="' + CX + '" cy="' + CY + '" rx="' + 1.45 * U + '" ry="18" fill="#94A3B8" fill-opacity="0.22"/>');
      function charge(x, y, r) {
        out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="#C3D1F6" stroke="' + CHARGE + '" stroke-width="1.4"/>', line(x - 0.5 * r, y, x + 0.5 * r, y, "stroke:" + CHARGE + ";stroke-width:2.2"));
      }
      charge(CX + 20, CY - 14, 9); charge(CX, CY - z + 4, 10);
      charge(CX - 1.3 * U, CY - 4, 10); charge(CX + 1.3 * U, CY + 4, 10);
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="12" fill="#CBD5E1" stroke="#1F2937" stroke-width="1.2"/>');
      charge(CX, CY + z - 4, 10); charge(CX - 20, CY + 14, 11);
      out.push(line(X - 60, Y, X + 60, Y, "stroke:#8A94A3;stroke-width:1.2;stroke-dasharray:4 4"), word(X - 66, Y + 5, vi ? "trung bình" : "mean", "end", "fill:#6B7280"));
      var rows = [["x² − y²", e.a, 1, AIMS], ["xy", e.b, 1, BETWEEN], ["z²", e.c, 1, AIMS], ["xz, yz", e.d, 2, BETWEEN]];
      rows.sort(function (p, q) { return q[1] - p[1]; });
      var at = rows.map(function (r) { return Y - K * r[1]; }), lab = at.slice(), k;
      for (k = 1; k < 4; k += 1) lab[k] = Math.max(lab[k], lab[k - 1] + 17);          // no two names on one place
      if (lab[3] > H - 14) { lab[3] = H - 14; for (k = 2; k >= 0; k -= 1) lab[k] = Math.min(lab[k], lab[k + 1] - 17); }
      rows.forEach(function (r, i) {
        var y = at[i], pair = rows.some(function (q) { return q !== r && Math.abs(q[1] - r[1]) < 0.01; }), x = pair ? (r[0] === "xy" || r[0] === "z²" ? X - 40 : X + 26) : X;
        for (var n = 0; n < r[2]; n += 1) { var a = x - 20 * r[2] + 40 * n + 2; out.push(line(a, y, a + 36, y, "stroke:" + r[3] + ";stroke-width:3.5")); }
        out.push(line(X + 76, y, X + 92, lab[i], "stroke:#8A94A3;stroke-width:0.8"), word(X + 98, lab[i] + 5, r[0], "start", lit(r[3])), word(X + 192, lab[i] + 5, (r[1] < 0 ? "−" : "+") + (vi ? Math.abs(r[1]).toFixed(2).replace(".", ",") : Math.abs(r[1]).toFixed(2)), "end", lit(r[3])));
      });
      return out.join("");
    },
  };
})());
