/* P2, chapter 12: current and time make a charge, the charge is a number of electrons, and z of them make one atom. */
chbFigure("amperes-to-grams", (function () {
  var W = 420, H = 330, TEAL = "var(--accent, #0f6868)", F = 96485.33212, X0 = 46, Y0 = 296, WX = 270, HY = 166, QM = 1800, MM = 2.1;
  var METALS = [
    { m: 107.8682, z: 1, sym: "Ag", key: "silver", en: "silver", vi: "bạc", fill: "#C9CFD8", ink: "#1B1F24" },
    { m: 63.546, z: 2, sym: "Cu", key: "copper", en: "copper", vi: "đồng", fill: "#A85F3E", ink: "#fff" },
    { m: 26.9815, z: 3, sym: "Al", key: "aluminium", en: "aluminium", vi: "nhôm", fill: "#BFA6A6", ink: "#1B1F24" },
  ];

  function text(cls, x, y, s, anchor) {
    return '<text class="' + cls + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, w, more) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke="' + colour + '" stroke-width="' + w + '"' + (more || "") + "/>";
  }
  function mass(k, q) { return METALS[k].m * q / (METALS[k].z * F); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.metal) - 1, q = v.amps * v.minutes * 60, e = 1000 * q / F;
      return { charge: q, electrons: e, atoms: e / METALS[k].z, mass: mass(k, q), say: q > 0 ? METALS[k].key : "nothing" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = "currentColor", out = [], k = Math.round(v.metal) - 1, me = METALS[k], i, x, y, px, py;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // six electrons, and the atoms that they make
      for (i = 0; i < 6; i++) {
        x = 150 + 44 * i;
        out.push('<circle cx="' + x + '" cy="26" r="8" fill="' + TEAL + '"/>', line(x - 4, 26, x + 4, 26, "var(--paper, #fff)", 1.6));
        y = 150 + 44 * (Math.floor(i / me.z) * me.z + (me.z - 1) / 2);
        out.push(line(x, 37, y + (x - y) * 0.25, 58, c, 0.9));
      }
      for (i = 0; i < 6 / me.z; i++) {
        x = 150 + 44 * (i * me.z + (me.z - 1) / 2);
        out.push('<circle cx="' + x + '" cy="76" r="16" fill="' + me.fill + '" stroke="currentColor" stroke-width="0.8"/>',
          '<text x="' + x + '" y="80" text-anchor="middle" font-size="12" fill="' + me.ink + '">' + me.sym + "</text>");
      }
      out.push(text("lab", 14, 30, vi ? "sáu electron" : "six electrons", "start"), text("lab", 14, 80, vi ? "tạo ra " + 6 / me.z + " nguyên tử" : "make " + 6 / me.z + " atoms", "start"));
      // the graph
      out.push(line(X0, Y0, X0 + WX + 14, Y0, c, 1), line(X0, Y0, X0, Y0 - HY - 6, c, 1));
      [0, 600, 1200, 1800].forEach(function (q) { out.push(line(X0 + WX * q / QM, Y0, X0 + WX * q / QM, Y0 + 4, c, 1), text("num", X0 + WX * q / QM, Y0 + 15, q)); });
      [0, 0.5, 1, 1.5, 2].forEach(function (g) { y = Y0 - HY * g / MM; out.push(line(X0 - 4, y, X0, y, c, 1), text("num", X0 - 7, y + 3.5, t.num(g, g % 1 ? 1 : 0), "end")); });
      out.push(text("num", X0 + WX / 2, Y0 + 29, vi ? "điện lượng, C" : "charge, C"), text("num", X0 + 6, Y0 - HY - 2, vi ? "khối lượng, g" : "mass, g", "start"));
      METALS.forEach(function (n, j) {
        y = Y0 - HY * mass(j, QM) / MM;
        out.push(line(X0, Y0, X0 + WX, y, j === k ? TEAL : c, j === k ? 2.4 : 1, j === k ? "" : ' stroke-opacity="0.5"'), text(j === k ? "lab" : "num", X0 + WX + 8, y + (j === 2 ? 1 : 4), vi ? n.vi : n.en, "start"));
      });
      px = X0 + WX * m.charge / QM; py = Y0 - HY * m.mass / MM;
      out.push(line(px, Y0, px, py, c, 0.8, ' stroke-dasharray="3 3"'), line(X0, py, px, py, c, 0.8, ' stroke-dasharray="3 3"'), '<circle cx="' + px.toFixed(1) + '" cy="' + py.toFixed(1) + '" r="5" fill="' + TEAL + '"/>');
      return out.join("");
    },
  };
})());
