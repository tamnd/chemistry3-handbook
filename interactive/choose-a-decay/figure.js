/* S13, chapter 12: a nucleus, a kind of radiation, and the two sums. The map shows the boxes around the nucleus, neutrons to
   the right and protons up. The answer stays hidden until the reader shows it. */
chbFigure("choose-a-decay", (function () {
  var W = 430, H = 222, X0 = 46, Y0 = 176, CW = 46, CH = 36;
  // symbol, mass number, proton number, and for alpha and beta: is the decay known?
  var NUCLEI = [["C", 14, 6, false, true], ["K", 40, 19, false, true], ["Fr", 223, 87, true, true], ["Ra", 226, 88, true, false],
    ["Ac", 227, 89, true, true], ["U", 238, 92, true, false]];
  var NAMES = { 4: "Be", 5: "B", 6: "C", 7: "N", 17: "Cl", 18: "Ar", 19: "K", 20: "Ca", 85: "At", 86: "Rn", 87: "Fr", 88: "Ra", 89: "Ac",
    90: "Th", 91: "Pa", 92: "U", 93: "Np" };
  var LOSS = [[4, 2, "α"], [0, -1, "β"], [0, 0, "γ"]], INK = ["#B45309", "#1D4ED8", "#6D28D9"];

  function mix(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, size) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' +
      (size ? ' style="font-size:' + size + 'px"' : "") + ">" + s + "</text>";
  }
  function signed(n) { return n < 0 ? "(\u2212" + -n + ")" : String(n); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = NUCLEI[v.who - 1], d = LOSS[v.kind - 1], a = n[1] - d[0], z = n[2] - d[1];
      return { a: n[1], z: n[2], a2: a, z2: z, name: NAMES[z] + "-" + a,
        say: !v.show ? "ask" : v.kind === 3 ? "gamma" : n[2 + v.kind] ? "real" : "sums" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, j;
      var hue = INK[v.kind - 1], d = LOSS[v.kind - 1], n0 = m.a - m.z, paint = ' stroke="' + hue + '" style="stroke:' + mix(hue) + '"';
      // columns: two neutrons less to one more; rows: two protons less to one more
      function cx(n) { return X0 + (n - n0 + 2.5) * CW; }
      function cy(z) { return Y0 - (z - m.z + 2.5) * CH; }
      for (i = 0; i <= 4; i++) {
        out.push('<line class="grid" x1="' + (X0 + i * CW) + '" y1="' + Y0 + '" x2="' + (X0 + i * CW) + '" y2="' + (Y0 - 4 * CH) + '"/>');
        out.push('<line class="grid" x1="' + X0 + '" y1="' + (Y0 - i * CH) + '" x2="' + (X0 + 4 * CW) + '" y2="' + (Y0 - i * CH) + '"/>');
      }
      for (j = -2; j <= 1; j++) {
        out.push(text("num", X0 - 6, cy(m.z + j) + 3.5, NAMES[m.z + j] + " " + (m.z + j), "end"));
        out.push(text("num", cx(n0 + j), Y0 + 13, n0 + j));
      }
      out.push(text("lab", X0 + 2 * CW, Y0 + 29, vi ? "số neutron" : "number of neutrons"));
      out.push(text("lab", 4, Y0 - 4 * CH - 9, vi ? "số proton" : "number of protons", "start"));
      out.push('<rect class="soft" x="' + (cx(n0) - CW / 2 + 2) + '" y="' + (cy(m.z) - CH / 2 + 2) + '" width="' + (CW - 4) + '" height="' + (CH - 4) + '"/>');
      out.push(text("lab", cx(n0), cy(m.z) + 4, NAMES[m.z] + "-" + m.a, "middle"));
      if (v.show && v.kind < 3) {
        var x1 = cx(n0), y1 = cy(m.z), x2 = cx(m.a2 - m.z2), y2 = cy(m.z2), q = Math.hypot(x2 - x1, y2 - y1), u = (x2 - x1) / q, w = (y2 - y1) / q;
        var s = Math.min((CW / 2 - 2) / Math.abs(u), (CH / 2 - 2) / Math.abs(w));
        out.push('<rect fill="none" stroke-width="1.8"' + paint + ' x="' + (x2 - CW / 2 + 2) + '" y="' + (y2 - CH / 2 + 2) + '" width="' + (CW - 4) + '" height="' + (CH - 4) + '"/>');
        out.push(text("lab", x2, y2 + 4, m.name));
        if (q - 2 * s > 6) {
          out.push('<line stroke-width="1.8"' + paint + ' x1="' + t.f2(x1 + s * u) + '" y1="' + t.f2(y1 + s * w) + '" x2="' + t.f2(x2 - s * u) + '" y2="' + t.f2(y2 - s * w) + '"/>');
          out.push('<circle r="3" fill="' + hue + '" style="fill:' + mix(hue) + '" cx="' + t.f2(x2 - s * u) + '" cy="' + t.f2(y2 - s * w) + '"/>');
        }
      }
      // the two sums
      var X = 256, a2 = v.show ? m.a2 : "?", z2 = v.show ? m.z2 : "?";
      out.push('<line class="muted" x1="244" y1="32" x2="244" y2="' + (Y0 + 6) + '"/>');
      out.push(text("lab", X, 46, NAMES[m.z] + "-" + m.a + " → " + (v.show ? m.name : "?") + " + " + d[2], "start", 15));
      out.push(text("num", X, 80, vi ? "phía trên: số khối" : "top: mass numbers", "start"));
      out.push(text("lab", X, 98, m.a + " = " + a2 + " + " + d[0], "start", 15));
      out.push(text("num", X, 126, vi ? "phía dưới: số proton" : "bottom: proton numbers", "start"));
      out.push(text("lab", X, 144, m.z + " = " + z2 + " + " + signed(d[1]), "start", 15));
      out.push(text("num", X, 172, vi ? "tia mang đi " + d[0] + " và " + signed(d[1]) : "the ray counts " + d[0] + " and " + signed(d[1]), "start"));
      return out.join("");
    },
  };
})());
