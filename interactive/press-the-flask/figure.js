/* O3, chapter 6: the factor of a rate constant under pressure on an axis of powers of two. See figure.yaml. */
chbFigure("press-the-flask", (function () {
  var W = 420, H = 270, X0 = 58, X1 = 400, Y0 = 122, K = 22, RT = 8.314462618 * 298.15, FAST = "#1D4ED8", SLOW = "#B45309", GREY = "#6B7280";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.dv * v.p;
      return { factor: Math.exp(-w / RT), height: w / 1000, say: w < 0 ? "faster" : w > 0 ? "slower" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      function X(p) { return X0 + (X1 - X0) * p / 250; }
      function Y(two) { return Y0 - K * two; }
      function text(x, y, words, side) { return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (side || "middle") + '">' + words + "</text>"; }
      var hex = m.say === "faster" ? FAST : m.say === "slower" ? SLOW : GREY;
      ["1/16", "1/8", "1/4", "1/2", "1", "2", "4", "8", "16"].forEach(function (w, k) {
        out.push('<line x1="' + X0 + '" y1="' + Y(k - 4) + '" x2="' + X1 + '" y2="' + Y(k - 4) + '" style="stroke-width:' + (k === 4 ? 1.2 : 0.5) + ";" + ink("stroke", GREY) + '"/>');
        out.push(text(X0 - 8, Y(k - 4) + 4, w, "end"));
      });
      for (i = 0; i <= 250; i += 50) out.push(text(X(i), 236, String(i)));
      out.push(text((X0 + X1) / 2, 257, vi ? "áp suất, MPa" : "pressure, MPa"), text(8, 15, vi ? "hệ số nhân" : "factor", "start"));
      var slope = -v.dv / RT / Math.LN2;
      out.push('<line x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + t.f2(Y(250 * slope)) + '" style="stroke-width:2.6;' + ink("stroke", hex) + '"/>');
      out.push('<line x1="' + t.f2(X(v.p)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.p)) + '" y2="' + t.f2(Y(v.p * slope)) + '" style="stroke-width:1.4;stroke-dasharray:3 3;' + ink("stroke", hex) + '"/>');
      out.push('<circle class="dot-a" r="5.5" cx="' + t.f2(X(v.p)) + '" cy="' + t.f2(Y(v.p * slope)) + '"/>');
      return out.join("");
    }
  };
})());
