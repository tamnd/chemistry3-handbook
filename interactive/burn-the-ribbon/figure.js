/* S15, chapter 5: mass of the oxide against mass of the magnesium. The words are in figure.yaml. The still twin is
   figs/S15/s15-05-burn-the-ribbon.py. */
chbFigure("burn-the-ribbon", (function () {
  var W = 400, H = 260, MARK = "#0F6868", RED = "#C20000", MG = 24.31, O = 16.0;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function X(v) { return 50 + 560 * v; }
  function Y(m) { return 212 - 150 * m; }
  function road(slope, name, solid) {                         // the line of one formula, with its name at the end
    return '<line stroke-width="' + (solid ? 2.4 : 1.2) + '"' + (solid ? "" : ' stroke-dasharray="5 4"') + " " + ink("stroke", solid ? MARK : "#6B7280") + ' x1="' + X(0) + '" y1="' + Y(0) + '" x2="' + X(0.5) + '" y2="' + Y(0.5 * slope).toFixed(1) + '"/>' +
      text("lab", X(0.5) + 8, Y(0.5 * slope) + 4, name, "start", solid ? MARK : "");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var oxide = Math.round(1000 * v.metal * (MG + O) / MG) / 1000;
      return { oxide: oxide, oxygen: Math.round(1000 * (oxide - v.metal)) / 1000, moles: Math.round(10000 * v.metal / MG) / 10000, say: v.metal < 0.15 ? "little" : "much" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, x = X(v.metal);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= 5; i++) out.push(line("grid", X(i / 10), Y(1.2), X(i / 10), Y(0)) + text("num", X(i / 10), 226, t.num(i / 10, i ? 1 : 0)));
      for (i = 0; i <= 6; i++) out.push(line("grid", X(0), Y(i / 5), X(0.5), Y(i / 5)) + text("num", 44, Y(i / 5) + 4, t.num(i / 5, i ? 1 : 0), "end"));
      out.push(line("axis", X(0), Y(0), X(0.5), Y(0)) + line("axis", X(0), Y(0), X(0), Y(1.2)));
      out.push(road((2 * MG + O) / (2 * MG), "Mg\u2082O", false) + road((MG + 2 * O) / MG, "MgO\u2082", false) + road((MG + O) / MG, "MgO", true));
      // the oxide as a pile: the metal below, and the oxygen that came in above it
      out.push('<line stroke-width="5" stroke-opacity="0.45" ' + ink("stroke", "#6B7280") + ' x1="' + x.toFixed(1) + '" y1="' + Y(0) + '" x2="' + x.toFixed(1) + '" y2="' + Y(v.metal).toFixed(1) + '"/>');
      out.push('<line stroke-width="5" stroke-opacity="0.6" ' + ink("stroke", RED) + ' x1="' + x.toFixed(1) + '" y1="' + Y(v.metal).toFixed(1) + '" x2="' + x.toFixed(1) + '" y2="' + Y(m.oxide).toFixed(1) + '"/>');
      out.push('<circle cx="' + x.toFixed(1) + '" cy="' + Y(m.oxide).toFixed(1) + '" r="5" stroke-width="1" ' + ink("fill", MARK) + "/>");
      out.push(text("lab", 14, 20, vi ? "khối lượng oxide, g" : "mass of the oxide, g", "start"));
      out.push(text("lab", (X(0) + X(0.5)) / 2, 248, vi ? "khối lượng magnesium, g" : "mass of the magnesium, g"));
      return out.join("");
    },
  };
})());
