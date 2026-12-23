/* P4, chapter 12: the limit 8RT/(3 eta) and the mean life of A. See figure.yaml. The viscosity of water is equation 7 of
   IAPWS R12-08 (iapws2011), as in figs/P4/_p4_12.py. */
chbFigure("limit-calculator", (function () {

  var W = 460, H = 210, R = 8.314462618, L = 40, X1 = 440;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function water(c) {
    var x = (c + 273.15) / 300;
    return 1e-6 * (280.68 * Math.pow(x, -1.9) + 511.45 * Math.pow(x, -7.7) + 61.131 * Math.pow(x, -19.6) + 0.45903 * Math.pow(x, -40));
  }
  function X(lg) { return L + (X1 - L) * (lg - 6) / 5; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var eta = water(v.warm) * Math.pow(10, v.thick), k = 1000 * 8 * R * (v.warm + 273.15) / (3 * eta), life = 1e6 / (k * Math.pow(10, v.partner));
      return { eta: 1000 * eta, limit: k / 1e9, life: life, say: v.thick >= 1.5 ? "thick" : v.thick <= -0.2 ? "thin" : v.warm >= 45 ? "warm" : "water" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", e, k = Math.log(m.limit * 1e9) / Math.LN10, lg = Math.log(m.life) / Math.LN10, u, words;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", L, 24, vi ? "giới hạn, L/(mol s), ở nước 25 °C là 7,4 tỉ" : "the limit in L/(mol s), in water at 25 °C 7.4 billion", "start"));
      for (e = 6; e <= 11; e++) {
        out.push(line("grid", X(e), 36, X(e), 96));
        out.push(text("num", X(e), 112, '10<tspan dy="-5" font-size="80%">' + e + "</tspan>"));
      }
      out.push(line("axis", L, 96, X1, 96), line("alt", X(9.8710), 36, X(9.8710), 96));
      out.push('<rect x="' + L + '" y="48" height="36" fill-opacity="0.75" width="' + t.f2(Math.max(0, X(k) - L)) + '" ' + ink("fill", "#0F6868") + "/>");
      u = lg < -3 ? [1e6, "ps"] : lg < 0 ? [1e3, "ns"] : lg < 3 ? [1, "µs"] : lg < 6 ? [1e-3, "ms"] : [1e-6, "s"];
      words = m.life * u[0];
      out.push(text("lab", L, 150, vi ? "A sống trung bình" : "A lives for, in the mean", "start"));
      out.push(text("lab", L, 182, t.num(words, words < 10 ? 1 : 0) + " " + u[1], "start", ' style="font-size:22px;fill:#0F6868"'));
      return out.join("");
    },
  };
})());
