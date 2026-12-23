/* S15, chapter 7: the moles of H2, O2 and H2O along the reaction. They all stop when the O2 is gone.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-07-run-until-one-is-gone.py. */
chbFigure("run-until-one-is-gone", (function () {
  var W = 420, H = 256, MARK = "#0F6868", BUILDS = "#1D4ED8", GREY = "#6B7280", WATER = "#0369A1", Y0 = 212, HIGH = 88, H2 = 4.00 / 2.016;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (more || "") + ">" + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.min(v.k, 10);
      return { h2: H2 - k / 10, o2: (10 - k) / 20, w: k / 10, say: k === 0 ? "start" : k === 10 ? "end" : "going" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", end = m.o2 === 0;
      function bar(x, name, n, first, hex, rest) {
        var h = HIGH * n, top = HIGH * first, s = "", i;
        /* the thin outline is the height at the start */
        if (first > 0 && n < first) s += '<rect class="ref" x="' + (x - 34) + '" y="' + (Y0 - top).toFixed(1) + '" width="68" height="' + (top - h).toFixed(1) + '"/>';
        if (n > 0) s += '<rect fill-opacity="0.35" stroke-width="1.4" x="' + (x - 34) + '" y="' + (Y0 - h).toFixed(1) + '" width="68" height="' + h.toFixed(1) + '" fill="' + hex + '" stroke="currentColor"/>';
        /* what is left over at the end is striped */
        if (rest) for (i = 1; 9 * i < h - 22; i++) s += '<line stroke-width="1" ' + ink("stroke", hex) + ' x1="' + (x - 34) + '" x2="' + (x + 34) + '" y1="' + (Y0 - 9 * i) + '" y2="' + (Y0 - 9 * i) + '"/>';
        return s + text(x, n > 0 ? Math.min(Y0 - 6, Y0 - h + (h > 24 ? 17 : -6)) : Y0 - 8, t.num(n, 2)) + text(x, Y0 + 18, name);
      }
      out.push(text(36, 22, "mol"));
      out.push(bar(90, "H\u2082", m.h2, H2, BUILDS, end) + bar(210, "O\u2082", m.o2, 0.5, GREY) + bar(330, "H\u2082O", m.w, 0, WATER));
      out.push('<line class="axis" x1="30" y1="' + Y0 + '" x2="390" y2="' + Y0 + '"/>');
      if (end) out.push('<rect fill="none" stroke-width="2" stroke-dasharray="6 4" ' + ink("stroke", MARK) + ' x="170" y="162" width="80" height="48" rx="6"/>');
      if (end) out.push(text(90, 248, vi ? "còn dư" : "left over", " " + ink("fill", MARK)) + text(210, 248, vi ? "đã hết" : "run out", " " + ink("fill", MARK)));
      return out.join("");
    },
  };
})());
