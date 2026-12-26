/* B1, chapter 9: the rate against the substrate with an invented inhibitor on the same seat or on another seat. See figure.yaml. */
chbFigure("slide-inhibitor", (function () {
  var W = 440, H = 290, X0 = 46, X1 = 420, TOP = 34, FOOT = 238, LAST = 20, I = "#C2410C";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 80%, var(--ink, #1a1a1a))"; }
  function X(s) { return X0 + (X1 - X0) * s / LAST; }
  function Y(r) { return FOOT - (FOOT - TOP) * r; }
  function rate(s, i, kind) { return kind ? s / (1 + s) / (1 + i) : s / (1 + i + s); }
  function way(i, kind) {
    var out = [], k, s;
    for (k = 0; k <= 120; k++) { s = LAST * Math.pow(k / 120, 2); out.push(X(s).toFixed(1) + "," + Y(rate(s, i, kind)).toFixed(1)); }
    return out.join(" ");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { half: v.kind ? 1 : 1 + v.amount, top: v.kind ? 100 / (1 + v.amount) : 100, right: 100 * rate(LAST, v.amount, v.kind) / rate(LAST, 0, 0), say: v.amount === 0 ? "none" : v.kind ? "other" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x = X(m.half), y = Y(m.top / 200);
      for (i = 0; i <= 4; i++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(i / 4) + '" y2="' + Y(i / 4) + '"/><text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + (Y(i / 4) + 4) + '">' + 25 * i + "</text>");
      for (i = 0; i <= LAST; i += 5) out.push('<text class="num" text-anchor="middle" x="' + X(i) + '" y="' + (FOOT + 16) + '">' + i + "</text>");
      out.push('<text class="lab" x="8" y="18">' + (vi ? "tốc độ, % của tốc độ cao nhất" : "rate, % of the highest rate") + '</text><text class="lab" text-anchor="end" x="' + X1 + '" y="' + (FOOT + 36) + '">' + (vi ? "cơ chất, theo đơn vị K_M" : "substrate, in units of K_M") + "</text>");
      out.push('<polyline class="ref" points="' + way(0, 0) + '"/>');
      out.push('<polyline points="' + way(v.amount, v.kind) + '" style="fill:none;stroke-width:3;' + ink("stroke", I) + '"/>');
      // the half of its own highest rate, with the lines to both axes
      out.push('<line class="ref" x1="' + t.f2(x) + '" x2="' + t.f2(x) + '" y1="' + FOOT + '" y2="' + t.f2(y) + '"/><line class="ref" x1="' + X0 + '" x2="' + t.f2(x) + '" y1="' + t.f2(y) + '" y2="' + t.f2(y) + '"/>');
      out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;' + ink("fill", I) + '"/>');
      return out.join("");
    }
  };
})());
