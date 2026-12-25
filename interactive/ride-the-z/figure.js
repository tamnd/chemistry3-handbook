/* B2, chapter 12: one electron on its way from water to NADPH. See figure.yaml. */
chbFigure("ride-the-z", (function () {
  var W = 420, H = 300, BLUE = "#1D4ED8", RED = "#B91C1C", ORANGE = "#C2410C", GREY = "#6B7280";
  // the potential in volts, the place from left to right, the H+ in the sac, the photons, the name
  var WAY = [
    [0.82, 0.04, 0, 0, "water", "nước", "water"],
    [1.25, 0.17, 1, 0, "the hole in P680", "lỗ trống ở P680", "hole2"],
    [-0.57, 0.17, 1, 1, "lifted in photosystem II", "được nâng lên ở hệ quang hóa II", "up2"],
    [-0.05, 0.34, 1, 1, "plastoquinone", "plastoquinone", "quinone"],
    [0.37, 0.505, 3, 1, "plastocyanin", "plastocyanin", "copper"],
    [0.57, 0.62, 3, 1, "the hole in P700", "lỗ trống ở P700", "hole1"],
    [-1.2, 0.62, 3, 2, "lifted in photosystem I", "được nâng lên ở hệ quang hóa I", "up1"],
    [-0.42, 0.78, 3, 2, "ferredoxin", "ferredoxin", "ferredoxin"],
    [-0.32, 0.93, 3, 2, "NADPH", "NADPH", "nadph"]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 80%, var(--ink, #1a1a1a))"; }
  function step(v) { return Math.max(0, Math.min(8, Math.round(v.n))); }
  function px(s) { return 58 + 345 * s; }
  function py(e) { return 62 + (e + 1.35) * 78; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = WAY[step(v)];
      return { volts: a[0], photons: a[3], protons: a[2], say: a[6] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = step(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function text(a, b, words, where) { return '<text class="lab" text-anchor="' + (where || "start") + '" x="' + t.f2(a) + '" y="' + t.f2(b) + '">' + words + "</text>"; }
      [-1, -0.5, 0, 0.5, 1].forEach(function (e) {
        out.push('<line x1="50" y1="' + t.f2(py(e)) + '" x2="412" y2="' + t.f2(py(e)) + '" style="stroke-width:1;stroke-opacity:.3;' + ink("stroke", GREY) + '"/>');
        out.push(text(44, py(e) + 5, (e < 0 ? "\u2212" : e > 0 ? "+" : "") + t.num(Math.abs(e), e ? 1 : 0), "end"));
      });
      out.push(text(12, 22, vi ? "vôn; ở trên thì nhường electron mạnh hơn" : "volts; above, the giver is stronger"));
      for (k = 0; k < 8; k++) {
        var a = WAY[k], b = WAY[k + 1], up = b[3] > a[3], done = k < n;
        out.push('<line x1="' + t.f2(px(a[1])) + '" y1="' + t.f2(py(a[0])) + '" x2="' + t.f2(px(b[1])) + '" y2="' + t.f2(py(b[0])) + '" stroke-linecap="round" style="stroke-width:' +
          (done ? 5 : 2) + ";stroke-opacity:" + (done ? 1 : 0.4) + ";" + ink("stroke", up ? RED : done ? BLUE : GREY) + '"/>');
      }
      WAY.forEach(function (a, i) {
        out.push('<line x1="' + t.f2(px(a[1]) - 13) + '" y1="' + t.f2(py(a[0])) + '" x2="' + t.f2(px(a[1]) + 13) + '" y2="' + t.f2(py(a[0])) + '"' + (i === 3 ? ' stroke-dasharray="4 3"' : "") +
          ' style="stroke-width:3;' + ink("stroke", BLUE) + '"/>');
      });
      var q = WAY[n];
      out.push('<circle cx="' + t.f2(px(q[1])) + '" cy="' + t.f2(py(q[0])) + '" r="9" style="stroke-width:2;stroke:var(--paper, #fff);' + ink("fill", BLUE) + '"/>');
      out.push(text(12, 44, (vi ? "electron đang ở: " : "the electron is at: ") + q[vi ? 5 : 4]));
      // the sac: one ring with a plus for each H+
      out.push(text(300, 288, vi ? "H⁺ trong túi:" : "H⁺ in the sac:", "end"));
      for (k = 0; k < 3; k++) {
        var x = 318 + 24 * k, on = k < q[2];
        out.push('<circle cx="' + x + '" cy="283" r="9" style="fill:none;stroke-width:2;stroke-opacity:' + (on ? 1 : 0.25) + ";" + ink("stroke", ORANGE) + '"/>');
        if (on) out.push('<path d="M' + (x - 5) + " 283h10M" + x + ' 278v10" style="fill:none;stroke-width:2;' + ink("stroke", ORANGE) + '"/>');
      }
      return out.join("");
    }
  };
})());
