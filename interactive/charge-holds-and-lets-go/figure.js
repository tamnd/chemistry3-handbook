/* P10, chapter 10: one ion on a surface with positive charges, in four steps: held, the decay, held weakly, gone with the stream; see figure.yaml.
   Schematic. Still picture: figs/P10/p10-10-box.py. */
chbFigure("charge-holds-and-lets-go", (function () {
  var W = 420, H = 250, TOP = 190, MO = "#0F766E", TC = "#C2410C", OX = "#B4453C", BETA = "#1D4ED8", WATER = "#2B6CB0", GRAIN = "#8C7A58";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function ion(x, y, hex, r) {
    var out = "";
    [[-1, -0.75], [1, -0.75], [-1, 0.75], [1, 0.75]].forEach(function (q) {
      out += '<circle fill-opacity="0.5" ' + ink("fill", OX) + ' r="' + (0.72 * r).toFixed(1) + '" cx="' + (x + 1.2 * r * q[0]).toFixed(1) + '" cy="' + (y + 1.2 * r * q[1]).toFixed(1) + '"/>';
    });
    return out + "<circle " + ink("fill", hex) + ' r="' + r + '" cx="' + x + '" cy="' + y + '"/>';
  }
  function arrow(x1, y, x2, hex) { return line(x1, y, x2, y, 'stroke-width="2" ' + ink("stroke", hex)) + "<path " + ink("fill", hex) + ' d="M' + (x2 + 7) + " " + y + "l-9 -4v8z" + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var after = v.step >= 2;
      return { protons: after ? 43 : 42, charge: after ? -1 : -2, say: ["held", "decay", "weak", "gone"][v.step - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, after = v.step >= 2, x = v.step === 4 ? 330 : 250, y = v.step === 4 ? 114 : v.step === 3 ? 158 : 166;
      out.push('<rect fill-opacity="0.14" ' + ink("fill", WATER) + ' x="10" y="40" width="400" height="150"/>');
      out.push('<rect fill-opacity="0.35" ' + ink("fill", GRAIN) + ' x="10" y="' + TOP + '" width="400" height="34"/>');
      for (k = 0; k < 10; k += 1) out.push(text("lab", 30 + 40 * k, TOP + 22, "+"));
      for (k = 0; k < 3; k += 1) out.push(arrow(40 + 130 * k, 56, 100 + 130 * k, WATER));
      out.push(text("lab", 10, 24, vi ? "dòng chất lỏng" : "the stream", "start"), text("lab", 210, 244, vi ? "bề mặt có điện tích dương" : "a surface with positive charges"));
      out.push(ion(110, 166, MO, 13), text("lab", 110, 134, "2\u2212"));
      out.push(ion(x, y, after ? TC : MO, 13), text("lab", x, y - 32, after ? "1\u2212" : "2\u2212"));
      if (v.step === 2) {
        out.push(line(268, 146, 318, 106, 'stroke-width="2" ' + ink("stroke", BETA)), "<circle " + ink("fill", BETA) + ' r="5" cx="324" cy="101"/>', text("lab", 334, 105, vi ? "electron" : "electron", "start"));
      }
      if (v.step === 4) out.push(arrow(360, 114, 392, WATER), '<path fill="none" stroke-width="1.6" stroke-dasharray="4 3" ' + ink("stroke", TC) + ' d="M252 170 Q260 134 302 120"/>');
      return out.join("");
    },
  };
})());
