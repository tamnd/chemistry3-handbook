/* P9, chapter 8: the cycle of Förster for 2-naphthol in five steps. The heights of the corners are to scale. See figure.yaml. */
chbFigure("around-the-square", (function () {
  var W = 480, H = 320, K = 6.02214076e23 * 6.62607015e-34 * 299792458 * 1e6, UNIT = 8.31446261815324 * 298.15 * Math.LN10 / 1000;
  var LEFT = (K / 329 + K / 360) / 2, RIGHT = (K / 350 + K / 425) / 2, BOTTOM = 9.5 * UNIT, TOP = BOTTOM + RIGHT - LEFT;
  var SAY = ["start", "photon", "proton", "second-photon", "closed"], ENERGY = [0, LEFT, BOTTOM, RIGHT, TOP];
  var BASE = 284, SCALE = 0.62, XA = 130, XB = 350, INK = "#1F2328", HUE = { light: "#6D28D9", proton: "#15803D", star: "#B45309" };
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function high(e) { return BASE - SCALE * e; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function arrow(x0, y0, x1, y1, hex) {
    var l = Math.hypot(x1 - x0, y1 - y0), dx = (x1 - x0) / l, dy = (y1 - y0) / l, a = [x1 - 11 * dx, y1 - 11 * dy];
    return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + a[0].toFixed(1) + '" y2="' + a[1].toFixed(1) + '" style="stroke-width:3;' + ink("stroke", hex) + '"/><polygon points="' +
      [[x1, y1], [a[0] - 5.5 * dy, a[1] + 5.5 * dx], [a[0] + 5.5 * dy, a[1] - 5.5 * dx]].map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ") + '" style="' + ink("fill", hex) + '"/>';
  }
  function corner(x, e, name, star, now) {
    var y = high(e), hex = star ? HUE.star : INK;
    return '<rect x="' + (x - 34) + '" y="' + (y - 15).toFixed(1) + '" width="68" height="30" rx="6" style="fill-opacity:' + (star ? 0.18 : 0.05) + ";stroke-width:" + (now ? 3 : 1.4) + ";" + ink("fill", hex) + ";" + ink("stroke", hex) + '"/>' + word(x, y + 5, name, "middle", null, true);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var k = Math.round(v.step) - 1; return { energy: ENERGY[k], sides: k, say: SAY[k] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.step), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', minus = "\u207b", light = vi ? "\u00e1nh s\u00e1ng" : "light";
      if (n >= 2) out += arrow(XA, high(0) - 18, XA, high(LEFT) + 18, HUE.light) + word(XA - 12, 166, t.num(LEFT, 1), "end", HUE.light, true) + word(XA - 12, 184, light, "end", HUE.light);
      if (n >= 3) out += arrow(XA + 40, high(0) - 2, XB - 40, high(BOTTOM) + 2, HUE.proton) + word((XA + XB) / 2, high(BOTTOM / 2) - 14, t.num(BOTTOM, 1), "middle", HUE.proton, true) + word((XA + XB) / 2, high(BOTTOM / 2) + 26, vi ? "trong b\u00f3ng t\u1ed1i" : "in the dark", "middle");
      if (n >= 4) out += arrow(XB, high(BOTTOM) - 18, XB, high(BOTTOM + RIGHT) + 18, HUE.light) + word(XB + 12, 150, t.num(RIGHT, 1), "start", HUE.light, true) + word(XB + 12, 168, light, "start", HUE.light);
      if (n >= 5) out += arrow(XA + 40, high(LEFT) - 1, XB - 40, high(BOTTOM + RIGHT) + 1, HUE.proton) + word((XA + XB) / 2, high(LEFT + TOP / 2) - 12, t.num(TOP, 1), "middle", HUE.proton, true) + word((XA + XB) / 2, high(LEFT + TOP / 2) + 24, vi ? "trong \u00e1nh s\u00e1ng" : "in light", "middle");
      else if (n >= 2) out += word((XA + XB) / 2, high(LEFT + TOP / 2) + 5, "?", "middle", HUE.star, true);
      out += corner(XA, 0, "HA", false, n === 1);
      if (n >= 2) out += corner(XA, LEFT, "HA*", true, n === 2);
      if (n >= 3) out += corner(XB, BOTTOM, "A" + minus, false, n === 3);
      if (n >= 4) out += corner(XB, BOTTOM + RIGHT, "A" + minus + "*", true, n === 4);
      return out + word(10, 22, "kJ/mol", "start");
    },
  };
})());
