/* B1, chapter 8: a run of the splitting of sucrose with the two numbers of 1913, with the products in the pocket and without them. See figure.yaml. */
chbFigure("slide-the-products", (function () {
  var W = 440, H = 290, X0 = 46, X1 = 428, TOP = 30, FOOT = 246, LONG = 750, KM = 16.45, RMAX = 0.7635, A = 1 / 58.8 + 1 / 91;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 80%, var(--ink, #1a1a1a))"; }
  function X(m) { return X0 + (X1 - X0) * m / LONG; }
  function Y(s) { return FOOT - (FOOT - TOP) * s; }
  // the minutes until the share x of the sugar s0 is split, with the brake a
  function minutes(x, s0, a) { return (x * s0 * (1 - KM * a) - KM * (1 + a * s0) * Math.log(1 - x)) / RMAX; }
  // the share after m minutes: the same formula turned over by halving
  function share(m, s0, a) {
    var low = 0, high = 1 - 1e-12, i, c;
    for (i = 0; i < 60; i++) { c = (low + high) / 2; if (minutes(c, s0, a) < m) low = c; else high = c; }
    return (low + high) / 2;
  }
  function way(s0, a) {
    var out = [], i, m;
    for (i = 0; i <= 160; i++) { m = LONG * Math.pow(i / 160, 1.4); out.push(X(m).toFixed(1) + "," + Y(share(m, s0, a)).toFixed(1)); }
    return out.join(" ");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.brake * A;
      return { ten: 100 * share(10, v.sugar, a), ninety: minutes(0.9, v.sugar, a), later: minutes(0.9, v.sugar, A) - minutes(0.9, v.sugar, 0), say: v.brake ? (v.sugar > 200 ? "thick" : "on") : "off" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      for (i = 0; i <= 4; i++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(i / 4) + '" y2="' + Y(i / 4) + '"/><text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + (Y(i / 4) + 4) + '">' + 25 * i + "</text>");
      for (i = 0; i <= LONG; i += 150) out.push('<text class="num" text-anchor="middle" x="' + t.f2(Math.min(X(i), W - 14)) + '" y="' + (FOOT + 16) + '">' + i + "</text>");
      out.push('<text class="lab" x="8" y="16">' + (vi ? "đường đã tách, %" : "sugar split, %") + '</text><text class="lab" text-anchor="end" x="' + X1 + '" y="' + (FOOT + 34) + '">' + (vi ? "thời gian, phút" : "time, minutes") + "</text>");
      // the run without the brake stays as a thin line, and the space between the two is what the brake costs
      if (v.brake) out.push('<polygon points="' + way(v.sugar, 0) + " " + way(v.sugar, A).split(" ").reverse().join(" ") + '" style="fill-opacity:0.16;' + ink("fill", "#B03A72") + '"/>');
      out.push('<polyline class="ref" points="' + way(v.sugar, 0) + '"/>');
      out.push('<polyline points="' + way(v.sugar, v.brake * A) + '" style="fill:none;stroke-width:3;' + ink("stroke", "#B03A72") + '"/>');
      if (m.ninety <= LONG) {
        out.push('<line class="ref" x1="' + t.f2(X(m.ninety)) + '" x2="' + t.f2(X(m.ninety)) + '" y1="' + FOOT + '" y2="' + Y(0.9) + '"/>');
        out.push('<circle cx="' + t.f2(X(m.ninety)) + '" cy="' + Y(0.9) + '" r="6" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;' + ink("fill", "#B03A72") + '"/>');
      }
      return out.join("");
    }
  };
})());
