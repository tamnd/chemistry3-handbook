/* F1, chapter 1: one energy of light on the scales of kJ/mol, eV and waves per centimetre, with its wave below. */
chbFigure("energy-in-four-units", (function () {
  var W = 440, H = 280, NUMBER = "#2F6690", UNIT = "#B3471B", WHOLE = "#0F6868", X0 = 84, K = 340 / 500;
  var LENGTH = 6.62607015e-34 * 299792458 * 6.02214076e23 * 1e6, EV = 96.4853321, WAVE = LENGTH / 1e7, BOND = 242.6;
  function word(x, y, s, colour, anchor) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '" style="' + (colour ? "fill:" + colour + ";" : "") + 'font-size:14px">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, wide, dash) {
    return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" style="stroke:' + colour + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:4 4" : "") + '"/>';
  }
  function scale(y, name, colour, marks) {
    var out = word(8, y + 5, name, colour, "start") + line(X0, y, X0 + 344, y, colour, 1.5);
    marks.forEach(function (m) { out += line(X0 + K * m[0], y - 4, X0 + K * m[0], y + 4, colour, 1.2) + word(X0 + K * m[0], y + 20, m[1], colour); });
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "lam" },
    model: function (v) {
      var e = LENGTH / v.lam;
      return { mole: Math.round(e), ev: Math.round(e / EV * 100) / 100, waves: Math.round(1e7 / v.lam), say: e > BOND ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", x = X0 + K * LENGTH / v.lam, b = X0 + K * BOND, k, d = "";
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += line(b, 26, b, 176, "#8A9299", 1.2, true) + word(b, 18, vi ? "đứt Cl-Cl" : "Cl-Cl breaks");
      out += line(x, 30, x, 172, WHOLE, 2.5);
      out += scale(50, "kJ/mol", NUMBER, [0, 100, 200, 300, 400, 500].map(function (n) { return [n, n]; }));
      out += scale(102, "eV", NUMBER, [0, 1, 2, 3, 4, 5].map(function (n) { return [n * EV, n]; }));
      out += scale(154, "cm⁻¹", UNIT, [0, 10000, 20000, 30000, 40000].map(function (n) { return [n * WAVE, n]; }));
      for (k = 0; k <= 344; k += 2) d += (k ? "L" : "M") + (X0 + k) + " " + (222 - 18 * Math.sin(2 * Math.PI * k * 5 / v.lam)).toFixed(1);
      out += '<path d="' + d + '" style="fill:none;stroke:' + WHOLE + ';stroke-width:2"/>' + word(8, 227, vi ? "sóng" : "wave", WHOLE, "start");
      out += line(X0, 252, X0 + v.lam / 5, 252, "#8A9299", 1.5) + line(X0, 247, X0, 257, "#8A9299", 1.5) + line(X0 + v.lam / 5, 247, X0 + v.lam / 5, 257, "#8A9299", 1.5);
      out += word(X0 + v.lam / 5 + 10, 257, v.lam + " nm", "", "start");
      return out;
    },
  };
})());
