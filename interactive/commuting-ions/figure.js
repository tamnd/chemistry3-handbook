/* E1, chapter 11: eight ions of a phone battery go to and fro, and as many electrons go through the wire; see figure.yaml.
   The still picture is figs/E1/e1-11-commuting-ions.py. */
chbFigure("commuting-ions", (function () {
  var W = 400, H = 232, ION = "#7E22CE", MINUS = "#1D4ED8", CARBON = "#374151", OXIDE = "#0F766E", N = 8, Y0 = 88, Y1 = 192;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function ball(x, y, r, hex, plus) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + hex + '"/><path d="M' + (x - r * 0.55) + " " + y + "h" + r * 1.1 +
      (plus ? "M" + x + " " + (y - r * 0.55) + "v" + r * 1.1 : "") + '" stroke="#fff" stroke-width="1.5"/>';
  }
  function arrow(x0, x1, y, hex, w) {
    var s = x1 > x0 ? -6 : 6;
    return '<path d="M' + x0 + " " + y + "H" + x1 + "M" + (x1 + s) + " " + (y - 4) + "L" + x1 + " " + y + "l" + s + ' 4" fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var there = N - v.n;
      return { left: there, right: v.n, percent: (100 * there) / N, grams: (there * 4 * 3600 * 6.94) / (N * 96485.33212),
        say: v.d ? (v.n === 0 ? "filled" : "charge") : (v.n === N ? "empty" : v.n === 0 ? "full" : "use") };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, k, y, step = (Y1 - Y0) / 4, go = v.d ? v.n > 0 : v.n < N;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="140" y="' + Y0 + '" width="120" height="' + (Y1 - Y0) + '" fill="#38BDF8" fill-opacity="0.13"/>');
      out.push('<path d="M95 ' + Y0 + "V34H172M228 34H305V" + Y0 + '" fill="none" stroke-width="2.4" ' + ink("stroke", "#52525B") + "/>");
      out.push('<rect x="172" y="20" width="56" height="28" rx="5" fill="none" stroke-width="1.6" ' + ink("stroke", "#374151") + "/>");
      out.push(text("num", 200, 38, v.d ? (vi ? "bộ sạc" : "charger") : (vi ? "máy" : "phone")));
      for (k = 0; k < 2; k++) {
        out.push('<rect x="' + (k ? 260 : 50) + '" y="' + Y0 + '" width="90" height="' + (Y1 - Y0) + '" fill="' + (k ? OXIDE : CARBON) + '" fill-opacity="0.12"/>');
        for (i = 0; i < 5; i++) out.push('<path d="M' + (k ? 260 : 50) + " " + (Y0 + i * step) + 'h90" stroke-width="' + (k ? 4 : 2.6) + '" ' + ink("stroke", k ? OXIDE : CARBON) + "/>");
      }
      // the last ion to go is the first one to come back, so the picture is the same on both ways
      for (i = 0; i < N; i++) {
        y = Y0 + step * (Math.floor(i / 2) + 0.5);
        out.push(ball((i < N - v.n ? 78 : 288) + 34 * (i % 2), y, 8.5, ION, 1));
      }
      if (go) {
        out.push(v.d ? arrow(240, 160, 140, ION, 2) : arrow(160, 240, 140, ION, 2));
        out.push(text("num", 200, 130, vi ? "ion" : "ions"));
        out.push(v.d ? arrow(292, 240, 62, MINUS, 1.8) : arrow(240, 292, 62, MINUS, 1.8), v.d ? arrow(160, 108, 62, MINUS, 1.8) : arrow(108, 160, 62, MINUS, 1.8));
        out.push(ball(130, 34, 6, MINUS, 0), ball(268, 34, 6, MINUS, 0));
        out.push(text("num", 200, 66, vi ? "electron" : "electrons"));
      }
      out.push(text("lab", 95, 210, vi ? "phía carbon" : "carbon side"), text("lab", 305, 210, vi ? "phía oxide" : "oxide side"), text("num", 200, 210, vi ? "chất lỏng" : "liquid"));
      return out.join("");
    },
  };
})());
