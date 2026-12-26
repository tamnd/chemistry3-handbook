/* A2, chapter 9: the two CH3 groups of N,N-dimethylmethanamide turn about the bond between C and N; see figure.yaml. */
chbFigure("exh-dmf-turns", (function () {
  var W = 460, H = 250, BLUE = "#1D4ED8", RED = "#BE123C", GREY = "#6B7280", CX = 118, CY = 118, S = 42;
  // C1 N2 C3 C4 O5, then the seven hydrogens; the bond from C4 to N2 lies on the first axis
  var ATOMS = [[2.132, -1.23, -0.131], [1.38, 0, 0], [2.11, 1.252, -0.051], [0, 0, 0], [-0.72, 0.99, 0], [1.48, -2.103, -0.04], [2.894, -1.267, 0.653],
    [2.614, -1.246, -1.113], [2.893, 1.237, 0.714], [2.567, 1.351, -1.04], [1.455, 2.108, 0.126], [-0.428, -1.015, 0.01]];
  var WHO = "CNCCOHHHHHHH", BONDS = [[0, 1], [1, 2], [1, 3], [3, 4], [0, 5], [0, 6], [0, 7], [2, 8], [2, 9], [2, 10], [3, 11]];
  var FILL = { C: "#4B5563", N: "#2563EB", O: "#DC2626", H: "#FFFFFF" };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function energy(a) { var s = Math.sin(a * Math.PI / 180); return 88 * s * s; }
  function X(a) { return 278 + a * 160 / 180; }
  function Y(e) { return 200 - e * 1.6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.angle;
      return { energy: energy(a), say: a < 15 ? "flat" : a > 165 ? "back" : a >= 80 && a <= 100 ? "top" : a < 90 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", a = v.angle * Math.PI / 180, i, path = "";
      var at = ATOMS.map(function (p, k) {
        var y = p[1], z = p[2];
        if (k !== 1 && k !== 3 && k !== 4 && k !== 11) { y = p[1] * Math.cos(a) - p[2] * Math.sin(a); z = p[1] * Math.sin(a) + p[2] * Math.cos(a); }
        return [CX + S * (p[0] - 1.1), CY - S * y, z];
      });
      var parts = BONDS.map(function (b) {
        var p = at[b[0]], q = at[b[1]], two = b[0] === 3 && b[1] === 4;
        return [(p[2] + q[2]) / 2 - 0.01, '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '" stroke-width="' + (two ? 8 : 4) + '" ' + ink("stroke", GREY) + "/>"];
      });
      at.forEach(function (p, k) {
        var s = WHO[k], r = (s === "H" ? 8.5 : 14) * (1 + 0.07 * p[2]), ring = k === 0 ? RED : k === 2 ? BLUE : "";
        parts.push([p[2], (ring ? '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + t.f2(r + 3.5) + '" fill="none" stroke-width="2.6" ' + ink("stroke", ring) + "/>" : "") +
          '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + t.f2(r) + '" fill="' + FILL[s] + '" stroke="#374151" stroke-width="0.8"/>' +
          (s === "H" || k === 0 || k === 2 ? "" : '<text x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 4.5) + '" text-anchor="middle" font-size="13" fill="#FFFFFF">' + (s === "C" ? "" : s) + "</text>")]);
      });
      parts.sort(function (p, q) { return p[0] - q[0]; }).forEach(function (p) { out.push(p[1]); });
      // the two numbers on their balls, the front one last; the back one is left out when it is hidden
      (at[0][2] < at[2][2] ? [0, 2] : [2, 0]).forEach(function (k, n) {
        var p = at[k], q = at[2 - k];
        if (n === 0 && Math.abs(p[1] - q[1]) < 18) return;
        out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="9.5" fill="' + FILL.C + '"/>',
          '<text x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) + '" text-anchor="middle" font-size="14" fill="#FFFFFF">' + (k ? "1" : "2") + "</text>");
      });
      out.push(text("lab", CX, 244, vi ? "hai nhóm CH₃: 1 và 2" : "the two CH₃ groups: 1 and 2"));
      out.push('<line class="axis" x1="278" y1="200" x2="438" y2="200"/><line class="axis" x1="278" y1="200" x2="278" y2="40"/>');
      [0, 90, 180].forEach(function (q) { out.push('<line class="axis" x1="' + X(q) + '" y1="200" x2="' + X(q) + '" y2="205"/>', text("num", X(q), 219, q + "°")); });
      [0, 50, 88].forEach(function (e) { out.push('<line class="axis" x1="274" y1="' + Y(e) + '" x2="278" y2="' + Y(e) + '"/>', text("num", 270, Y(e) + 4, String(e), "end")); });
      out.push(text("lab", 278, 24, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start"), text("lab", 358, 244, vi ? "góc quay" : "angle of the turn"));
      for (i = 0; i <= 90; i++) path += (i ? "L" : "M") + t.f2(X(2 * i)) + " " + t.f2(Y(energy(2 * i)));
      out.push('<path d="' + path + '" fill="none" stroke-width="2.2" ' + ink("stroke", GREY) + "/>");
      out.push('<circle cx="' + t.f2(X(v.angle)) + '" cy="' + t.f2(Y(m.energy)) + '" r="6" ' + ink("fill", RED) + "/>");
      return out.join("");
    },
  };
})());
