/* M2, chapter 6: the pull in the NaCl type and in the CsCl type when the second one has a longer distance.
   The still twin is figs/M2/m2-06-one-number.py. */
chbFigure("same-distance-other-type", (function () {
  var W = 460, H = 270, C = 138935, SALT = 1.74756, CAESIUM = 1.76267, WARM = "#B45309", COOL = "#1D4ED8";
  function bar(y, e, ink, name) {
    var w = 280 * (e - 700) / 300;
    return '<rect x="90" y="' + y + '" width="' + w.toFixed(1) + '" height="38" style="fill:color-mix(in srgb, ' + ink + ' 40%, var(--bg, #fff));stroke:' + ink + '" stroke-width="1.4"/>' +
      '<text class="lab" text-anchor="end" x="80" y="' + (y + 25) + '">' + name + "</text>" +
      '<text class="num" x="' + (98 + w).toFixed(1) + '" y="' + (y + 25) + '">\u2212' + e.toFixed(0) + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = SALT * C / v.r, b = CAESIUM * C / (v.r * (1 + v.longer / 100)), d = b - a;
      return { salt: -a, caesium: -b, gain: d, say: d > 1 ? "eight" : d < -1 ? "six" : "even" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = "", e, x;
      for (e = 700; e <= 1000; e += 100) {
        x = 90 + 280 * (e - 700) / 300;
        s += '<line class="grid" x1="' + x + '" y1="40" x2="' + x + '" y2="190"/><text class="num" text-anchor="middle" x="' + x + '" y="208">\u2212' + e + "</text>";
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + s + bar(58, -m.salt, COOL, "NaCl") + bar(132, -m.caesium, WARM, "CsCl") +
        '<text class="lab" x="90" y="26">' + (vi ? "lực hút của các điện tích (kJ/mol)" : "pull of the charges (kJ/mol)") + "</text>" +
        '<text class="lab" text-anchor="middle" x="230" y="240">' + (vi ? "hai kiểu, khoảng cách " : "two types, distances ") + v.r.toFixed(0) + (vi ? " và " : " and ") + (v.r * (1 + v.longer / 100)).toFixed(0) + " pm</text>";
    },
  };
})());
