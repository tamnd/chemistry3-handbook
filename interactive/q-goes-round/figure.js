/* B2, chapter 10: two rounds of Q at Complex III, step by step; see figure.yaml. */
chbFigure("q-goes-round", (function () {
  var W = 440, H = 330, BLUE = "#2563EB", ORANGE = "#D97706", RUST = "#C2570C", QUIET = "#6B7280", BODY = "#475569", TOP = 108, LOW = 222;
  // after each step: electrons on the tray at the outer place (-1: no tray), H+ on it, H+ outside, loaded cytochromes, electrons on the inner tray, H+ from inside
  var AFTER = [
    [-1, 0, 0, 0, 0, 0], [2, 2, 0, 0, 0, 0], [1, 0, 2, 1, 0, 0], [0, 0, 2, 1, 1, 0],
    [2, 2, 2, 1, 1, 0], [1, 0, 4, 2, 1, 0], [0, 0, 4, 2, 2, 2]
  ];
  var SAY = ["start", "comes", "splits", "crosses", "second", "again", "full"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function dot(x, y) { return '<circle cx="' + x + '" cy="' + y + '" r="5" style="stroke:none;' + ink("fill", BLUE) + '"/>'; }
  function plus(x, y) {
    return '<circle cx="' + x + '" cy="' + y + '" r="8" style="fill:var(--paper, #fff);stroke-width:1.8;' + ink("stroke", ORANGE) + '"/><path d="M' + (x - 4) + " " + y + "h8M" + x + " " + (y - 4) + 'v8" style="fill:none;stroke-width:1.8;' + ink("stroke", ORANGE) + '"/>';
  }
  function tray(x, y, n) {
    var out = '<rect x="' + (x - 17) + '" y="' + (y - 17) + '" width="34" height="34" rx="3" style="fill:' + (n > 1 ? "color-mix(in srgb, " + BLUE + " 22%, var(--paper, #fff))" : "var(--paper, #fff)") + ";stroke-width:2;" + ink("stroke", BLUE) + '"/>';
    return out + (n === 1 ? dot(x, y) : n === 2 ? dot(x - 7, y) + dot(x + 7, y) : "");
  }
  function arrow(d, hex) { return '<path d="' + d + '" style="fill:none;stroke-width:2.4;' + ink("stroke", hex) + '"/>'; }
  function head(x, y, dx, dy, hex) {
    return '<path d="M' + x + " " + y + "L" + (x - 9 * dx - 4.5 * dy) + " " + (y - 9 * dy + 4.5 * dx) + "L" + (x - 9 * dx + 4.5 * dy) + " " + (y - 9 * dy - 4.5 * dx) + 'Z" style="stroke:none;' + ink("fill", hex) + '"/>';
  }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = AFTER[v.step];
      return { out: a[2], taken: a[5], cyt: a[3], used: (v.step >= 4 ? 2 : v.step >= 1 ? 1 : 0) - (a[4] === 2 ? 1 : 0), say: SAY[v.step] };
    },
    draw: function (v, m, t) {
      var a = AFTER[v.step], vi = t.lang === "vi", k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<rect x="0" y="' + TOP + '" width="' + W + '" height="' + (LOW - TOP) + '" style="fill:' + QUIET + ';fill-opacity:0.13;stroke:none"/>';
      for (k = 0; k < 40; k++) [TOP, LOW].forEach(function (y) { out += '<circle cx="' + (5.5 + 11 * k) + '" cy="' + y + '" r="4.6" style="fill:' + QUIET + ';fill-opacity:0.4;stroke:none"/>'; });
      out += '<rect x="130" y="88" width="180" height="156" rx="12" style="fill:color-mix(in srgb, ' + BODY + ' 14%, var(--paper, #fff));stroke-width:2;' + ink("stroke", BODY) + '"/>' + text(220, 170, "III");
      // the outer place is at (175, 125), the inner one at (265, 205)
      out += a[0] < 0 ? '<rect x="158" y="108" width="34" height="34" rx="3" style="fill:none;stroke-width:1.5;stroke-dasharray:4 4;' + ink("stroke", BLUE) + '"/>' : tray(175, 125, a[0]);
      if (a[1]) out += plus(164, 97) + plus(186, 97);
      out += tray(265, 205, a[4]);
      if (a[5]) out += plus(254, 234) + plus(276, 234);
      for (k = 0; k < 4; k++) if (k < a[2]) out += plus(100 + 24 * k, 40);
      for (k = 0; k < 2; k++) {
        out += '<circle cx="' + (262 + 42 * k) + '" cy="56" r="16" style="' + (k < a[3] ? "fill:color-mix(in srgb, " + RUST + " 30%, var(--paper, #fff))" : "fill:var(--paper, #fff)") + ";stroke-width:2;" + ink("stroke", RUST) + '"/>';
        if (k < a[3]) out += dot(262 + 42 * k, 56);
      }
      for (k = 0; k < 2; k++) if (k >= a[5]) out += plus(254 + 22 * k, 282);
      if (v.step === 1 || v.step === 4) out += arrow("M60 125H140", QUIET) + head(152, 125, 1, 0, QUIET);
      if (v.step === 2 || v.step === 5) {
        out += arrow("M175 84V62", ORANGE) + head(175, 54, 0, -1, ORANGE) + arrow("M196 118Q" + (v.step === 2 ? "238 112 246 84" : "272 116 292 86"), BLUE);
        out += v.step === 2 ? head(249, 74, 0.28, -0.96, BLUE) : head(297, 76, 0.45, -0.89, BLUE);
      }
      if (v.step === 3 || v.step === 6) out += arrow("M188 146Q200 192 232 202", BLUE) + head(243, 205, 0.97, 0.24, BLUE);
      if (v.step === 6) out += arrow("M265 274V258", ORANGE) + head(265, 248, 0, -1, ORANGE);
      out += text(8, 18, vi ? "phía ngoài" : "outside", "start") + text(8, H - 10, vi ? "phía trong" : "inside", "start");
      out += text(328, 60, "cytochrome c", "start") + text(330, 210, a[4] === 2 ? (vi ? "lại đầy" : "full again") : a[4] === 1 ? (vi ? "Q, nửa đầy" : "Q, half") : (vi ? "Q, rỗng" : "Q, empty"), "start");
      out += text(62, 146, a[0] < 0 ? "" : a[0] === 2 ? "QH₂" : a[0] === 0 ? (vi ? "Q, rỗng" : "Q, empty") : (vi ? "Q, nửa đầy" : "Q, half"));
      return out;
    },
  };
})());
