/* E4, Chapter 9: six minerals of a granite in the beaker after a time that you choose. See figure.yaml. */
chbFigure("wea-granite-over-time", (function () {
  var X0 = 48, X1 = 460, Y0 = 210, Y1 = 50, GREY = "#6B7280";
  var MINERALS = [["andesine", 34158.989602886584, "#5B8DB8", "andesine", "andesine"], ["biotite", 232777.65309248888, "#6B4423", "biotite", "biotite"], ["kfeldspar", 276488.5261913115, "#C97B84", "K-feldspar", "feldspar kali"],
    ["albite", 339529.7618737341, "#1E5B8A", "albite", "albite"], ["muscovite", 2802422.6515155276, "#7A7A52", "muscovite", "muscovite"], ["quartz", 15276770.0431635, "#8B93A1", "quartz", "thạch anh"]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function share(life, years) { return 100 * Math.pow(Math.max(0, 1 - years / life), 3); }
  return {
    view: "0 0 476 300",
    model: function (v) {
      var years = Math.pow(10, v.power), s = MINERALS.map(function (q) { return share(q[1], years); });
      return { years: years, andesine: s[0], biotite: s[1], kfeldspar: s[2], albite: s[3], muscovite: s[4], quartz: s[5],
        say: s[0] >= 99 ? "whole" : s[0] > 0 ? "going" : s[3] > 0 ? "feldspar" : s[4] > 0 ? "mica" : s[5] > 0 ? "sand" : "gone" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="300"/>', k, y, wide = (X1 - X0) / 6;
      for (k = 0; k <= 100; k += 50) {
        y = Y0 - (Y0 - Y1) * k / 100;
        out += '<line x1="' + X0 + '" y1="' + f1(y) + '" x2="' + X1 + '" y2="' + f1(y) + '" stroke="' + GREY + '" stroke-opacity="0.35" stroke-width="1"/>' + text(X0 - 6, y + 4, k, 'text-anchor="end"');
      }
      out += text(X0 - 30, 28, vi ? "còn lại, %" : "left, %");
      MINERALS.forEach(function (q, i) {
        var x = X0 + wide * (i + 0.18), h = (Y0 - Y1) * m[q[0]] / 100;
        out += '<rect x="' + f1(x) + '" y="' + Y1 + '" width="' + f1(0.64 * wide) + '" height="' + (Y0 - Y1) + '" fill="none" stroke="' + GREY + '" stroke-opacity="0.5" stroke-dasharray="3 3" stroke-width="1"/>';
        if (h > 0) out += '<rect x="' + f1(x) + '" y="' + f1(Y0 - h) + '" width="' + f1(0.64 * wide) + '" height="' + f1(h) + '" fill-opacity="0.75" style="' + ink("fill", q[2]) + '"/>';
        out += text(x + 0.32 * wide, Y0 + (i % 2 ? 40 : 20), vi ? q[4] : q[3], 'text-anchor="middle" style="' + ink("fill", q[2]) + '"');
      });
      return out + text((X0 + X1) / 2, 284, (vi ? "sau " : "after ") + String(Math.round(m.years < 100 ? m.years : Number(m.years.toPrecision(2)))).replace(/\B(?=(\d{3})+$)/g, vi ? "\u202f" : ",") + (vi ? " năm" : " years"), 'text-anchor="middle"');
    }
  };
})());
