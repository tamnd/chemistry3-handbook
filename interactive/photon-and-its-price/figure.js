/* B2, chapter 12: the energy of a mole of photons from 400 to 750 nm. See figure.yaml. */
chbFigure("photon-and-its-price", (function () {
  var W = 420, H = 270, RED = "#B91C1C";
  var COLOUR = ["#6D28D9", "#1D4ED8", "#0E7490", "#15803D", "#C2410C", "#DC2626", "#991B1B", "#5B2121"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 80%, var(--ink, #1a1a1a))"; }
  function step(v) { return Math.max(0, Math.min(7, Math.round(v.n))); }
  function energy(nm) { return 119626.57 / nm; }                                       // N h c in kJ/mol times nm
  function px(nm) { return 48 + (nm - 380) * 0.62; }
  function py(e) { return 228 - (e - 100) * 0.6; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = step(v), nm = 400 + 50 * n;
      return { nm: nm, energy: energy(nm), volts: energy(nm) / 96.485, say: n < 3 ? "blue" : n < 5 ? "green" : n < 7 ? "red" : "beyond" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = step(v), nm = m.nm, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x, k;
      function text(a, b, words, where) { return '<text class="lab" text-anchor="' + (where || "start") + '" x="' + t.f2(a) + '" y="' + t.f2(b) + '">' + words + "</text>"; }
      function line(a, b, c, d, w) { return '<line x1="' + t.f2(a) + '" y1="' + t.f2(b) + '" x2="' + t.f2(c) + '" y2="' + t.f2(d) + '" style="stroke-width:' + w + ";" + ink("stroke", "#6B7280") + '"/>'; }
      var wave = [];
      for (x = 0; x <= 300; x += 3) wave.push(t.f2(20 + x) + "," + t.f2(28 - 13 * Math.sin(2 * Math.PI * x / (0.1 * nm))));
      out.push('<polyline points="' + wave.join(" ") + '" style="fill:none;stroke-width:3;' + ink("stroke", COLOUR[n]) + '"/>');
      out.push(text(332, 33, nm + " nm"));
      out.push(line(48, 228, 290, 228, 1.2), line(48, 228, 48, 90, 1.2));
      [100, 200, 300].forEach(function (e) { out.push(text(42, py(e) + 5, String(e), "end"), line(44, py(e), 48, py(e), 1.2)); });
      [400, 500, 600, 700].forEach(function (q) { out.push(text(px(q), 245, String(q), "middle"), line(px(q), 228, px(q), 232, 1.2)); });
      out.push(text(48, 76, vi ? "kJ cho một mol photon" : "kJ for a mole of photons"));
      out.push(text(169, 264, vi ? "bước sóng, nm" : "wavelength, nm", "middle"));
      var curve = [];
      for (x = 385; x <= 765; x += 5) curve.push(t.f2(px(x)) + "," + t.f2(py(energy(x))));
      out.push('<polyline points="' + curve.join(" ") + '" style="fill:none;stroke-width:2;' + ink("stroke", "#6B7280") + '"/>');
      for (k = 0; k < 8; k++) {
        var q = 400 + 50 * k;
        out.push('<circle cx="' + t.f2(px(q)) + '" cy="' + t.f2(py(energy(q))) + '" r="' + (k === n ? 9 : 4) + '" style="' + ink("fill", COLOUR[k]) + '"/>');
      }
      // the lift: 42 pixels for one volt
      var top = 228 - 42 * m.volts;
      out.push(line(330, 228, 400, 228, 2.5), line(345, top, 385, top, 2.5));
      out.push('<line x1="365" y1="224" x2="365" y2="' + t.f2(top + 14) + '" style="stroke-width:4;' + ink("stroke", RED) + '"/>');
      out.push('<path d="M365 ' + t.f2(top + 3) + "l-7 13h14z" + '" style="' + ink("fill", RED) + '"/>');
      out.push('<circle cx="365" cy="' + t.f2(top - 8) + '" r="5" style="' + ink("fill", "#1D4ED8") + '"/>');
      out.push(text(365, 247, vi ? "một lần nâng" : "one lift", "middle"));
      return out.join("");
    }
  };
})());
