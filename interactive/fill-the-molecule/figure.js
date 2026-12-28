/* P1, chapter 12: the levels from the 2p orbitals of two equal atoms, filled from B2 to Ne2; see figure.yaml. */
chbFigure("fill-the-molecule", (function () {
  var W = 400, H = 240, UP = "#B3471B", DOWN = "#0F6868";
  // name, electrons from the 2p orbitals, is sigma above pi?, measured length in pm, the text
  var LIST = [["B₂", 2, 1, 159.0, "b2"], ["C₂", 4, 1, 124.3, "c2"], ["N₂⁺", 5, 1, 111.6, "n2plus"], ["N₂", 6, 1, 109.8, "n2"],
    ["O₂⁺", 7, 0, 111.6, "o2plus"], ["O₂", 8, 0, 120.8, "o2"], ["O₂⁻", 9, 0, 135, "o2minus"], ["F₂", 10, 0, 141.2, "f2"],
    ["Ne₂", 12, 0, 0, "ne2"]];

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var it = LIST[Math.round(v.particle) - 1], left = it[1], low = 0, high = 0, singles = 0;
      var rows = it[2] ? [["π", 190, 2, 0], ["σ", 158, 1, 0]] : [["σ", 200, 1, 0], ["π", 172, 2, 0]];
      rows = rows.concat([["π*", 90, 2, 1], ["σ*", 50, 1, 1]]).map(function (r) {
        var n = Math.min(left, 2 * r[2]), first = Math.min(n, r[2]), in_ = [], i;
        left -= n;
        for (i = 0; i < r[2]; i++) { in_.push(i < first ? (i < n - first ? 2 : 1) : 0); }
        in_.forEach(function (k) { if (k === 1) { singles++; } });
        if (r[3]) { high += n; } else { low += n; }
        return { name: r[0], y: r[1], up: r[3], full: in_ };
      });
      return { it: it, rows: rows, electrons: it[1], order: (low - high) / 2, singles: singles, say: it[4] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function arrow(x, y, s) {
        return '<path fill="none" stroke="currentColor" stroke-width="1.8" d="M' + x + " " + (y + s * 11) + "V" + (y - s * 11) + "l" + (-4 * s) + " " + (6 * s) + '"/>';
      }
      m.rows.forEach(function (r) {
        var n = r.full.length, i, x;
        for (i = 0; i < n; i++) {
          x = 115 + (i - (n - 1) / 2) * 56;
          out.push('<line stroke-width="3" ' + mix("stroke", r.up ? UP : DOWN) + ' x1="' + (x - 22) + '" y1="' + r.y + '" x2="' + (x + 22) + '" y2="' + r.y + '"/>');
          if (r.full[i]) { out.push(arrow(r.full[i] === 2 ? x - 5 : x, r.y, 1)); }
          if (r.full[i] === 2) { out.push(arrow(x + 5, r.y, -1)); }
        }
        out.push(text("lab", n === 2 ? 185 : 157, r.y + 5, r.name));
      });
      var d = m.it[3], cx = 305, u = 0.62;
      out.push(text("lab", cx, 50, m.it[0]));
      if (d) {
        out.push('<line stroke="currentColor" stroke-width="' + t.f2(2 + 2.4 * m.order) + '" stroke-opacity="0.35" x1="' + t.f2(cx - u * d / 2) + '" y1="120" x2="' + t.f2(cx + u * d / 2) + '" y2="120"/>');
        [-1, 1].forEach(function (s) { out.push('<circle fill="currentColor" r="6" cx="' + t.f2(cx + s * u * d / 2) + '" cy="120"/>'); });
        out.push(text("lab", cx, 155, d + " pm"));
        out.push(text("lab", cx, 175, vi ? "(đo được)" : "(measured)"));
      } else {
        out.push(text("lab", cx, 125, vi ? "không có liên kết" : "no bond"));
      }
      return decimals(out.join(""), t);
    },
  };
})());
