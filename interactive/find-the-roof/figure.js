/* A3, chapter 1: a large peak and a small one behind an amplifier, and a roof at 1 V. See figure.yaml. */
chbFigure("find-the-roof", (function () {
  var W = 420, H = 260, X0 = 44, X1 = 404, FOOT = 214, HIGH = 30, LARGE = 0.5, SMALL = 0.02, ROOF = 1, BLUE = "#1D4ED8", RED = "#B45309", NOISE = [];

  // 401 numbers with a width of 0.012 V, from a fixed seed
  (function () {
    var u = 20261, i, a, b;
    function next() { u = u * 16807 % 2147483647; return u / 2147483647; }
    for (i = 0; i <= 400; i++) {
      a = next();
      b = next();
      NOISE.push(0.012 * Math.sqrt(-2 * Math.log(a)) * Math.cos(2 * Math.PI * b));
    }
  })();
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function X(t) { return X0 + (X1 - X0) * t / 10; }
  function Y(u) { return FOOT - (FOOT - HIGH) * u / 1.2; }
  function bell(t, at) { return Math.exp(-Math.pow((t - at) / 0.45, 2)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { real: LARGE * v.g, shown: Math.min(ROOF, LARGE * v.g), small: SMALL * v.g,
        say: LARGE * v.g < ROOF ? "whole" : LARGE * v.g === ROOF ? "touch" : v.g < 10 ? "flat" : "clear" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], i, s;
      [0, 0.5, 1].forEach(function (u) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(u)) + '" x2="' + X1 + '" y2="' + t.f2(Y(u)) + '"/>');
        out.push('<text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + t.f2(Y(u) + 3.5) + '">' + t.num(u, 1) + "</text>");
      });
      for (i = 0; i <= 400; i++) {
        s = i / 40;
        pts.push(t.f2(X(s)) + "," + t.f2(Y(Math.min(ROOF, v.g * (LARGE * bell(s, 3) + SMALL * bell(s, 7)) + NOISE[i]))));
      }
      out.push('<line x1="' + X0 + '" y1="' + t.f2(Y(ROOF)) + '" x2="' + X1 + '" y2="' + t.f2(Y(ROOF)) + '" style="stroke-width:1.4;stroke-dasharray:6 4;' + ink("stroke", RED) + '"/>');
      out.push('<text class="lab" text-anchor="end" x="' + X1 + '" y="' + t.f2(Y(ROOF) - 7) + '">' + (vi ? "mái" : "roof") + "</text>");
      out.push('<polyline points="' + pts.join(" ") + '" style="fill:none;stroke-width:1.6;' + ink("stroke", BLUE) + '"/>');
      out.push('<text class="lab" text-anchor="middle" x="' + t.f2(X(3)) + '" y="' + (FOOT + 24) + '">' + (vi ? "đỉnh lớn" : "large") + "</text>");
      out.push('<text class="lab" text-anchor="middle" x="' + t.f2(X(7)) + '" y="' + (FOOT + 24) + '">' + (vi ? "đỉnh nhỏ" : "small") + "</text>");
      out.push('<text class="lab" x="10" y="16">' + (vi ? "điện áp, V" : "voltage, V") + "</text>");
      out.push('<text class="lab" text-anchor="end" x="' + X1 + '" y="' + (FOOT + 40) + '">' + (vi ? "thời gian" : "time") + "</text>");
      return out.join("");
    }
  };
})());
