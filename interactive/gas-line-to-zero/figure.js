/* P3, chapter 1: the ratio of the pressures in boiling water and at the triple point, for three gases, against the density. The reader
   makes the gas thinner; see figure.yaml. The straight lines come from the data of data/P3/gas-thermometer. */
chbFigure("gas-line-to-zero", (function () {
  var W = 400, H = 240, END = 1.36595, X0 = 60, X1 = 330, Y0 = 200, Y1 = 30, LO = 1.365, HI = 1.371;
  var GAS = [
    { key: "co2", slope: 0.1076, hex: "#B45309", en: "carbon dioxide", vi: "carbon dioxide", dash: "7 3" },
    { key: "n2", slope: 0.0226, hex: "#1D4ED8", en: "nitrogen", vi: "nitơ", dash: "" },
    { key: "he", slope: -0.0006, hex: "#0F6868", en: "helium", vi: "helium", dash: "2 3" }
  ];

  function X(d) { return X0 + (X1 - X0) * d / 0.05; }
  function Y(r) { return Y0 - (Y0 - Y1) * (r - LO) / (HI - LO); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = { say: v.rho < 0.0005 ? "zero" : v.rho < 0.025 ? "near" : "apart" };
      GAS.forEach(function (g) { m[g.key] = 273.16 * (END + g.slope * v.rho); });
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [];
      function num(x, d) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [1.365, 1.366, 1.367, 1.368, 1.369, 1.37, 1.371].forEach(function (r) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(r)) + '" x2="' + X1 + '" y2="' + t.f2(Y(r)) + '"/>');
        out.push(text("num", X0 - 6, Y(r) + 3.5, num(r, 3), "end"));
      });
      [0, 0.01, 0.02, 0.03, 0.04].forEach(function (d) { out.push(text("num", X(d), Y0 + 14, d ? num(d, 2) : "0")); });
      [373, 373.5, 374, 374.5].forEach(function (k) {
        out.push('<line class="axis" x1="' + X1 + '" y1="' + t.f2(Y(k / 273.16)) + '" x2="' + (X1 + 5) + '" y2="' + t.f2(Y(k / 273.16)) + '"/>');
        out.push(text("num", X1 + 9, Y(k / 273.16) + 3.5, num(k, 1) + " K", "start"));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push('<line class="axis" x1="' + X1 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y1 + '"/>');
      out.push(text("lab", X0 + 8, Y1 - 10, vi ? "tỉ số hai áp suất" : "ratio of the two pressures", "start"));
      out.push(text("lab", X1 + 8, Y0 + 32, vi ? "mật độ (mol/L)" : "density (mol/L)", "end"));
      out.push('<line x1="' + t.f2(X(v.rho)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.rho)) + '" y2="' + Y1 + '" stroke-width="1" stroke-dasharray="3 3" ' + ink("stroke", "#6B7280") + "/>");
      GAS.forEach(function (g) {
        out.push('<line x1="' + X0 + '" y1="' + t.f2(Y(END)) + '" x2="' + t.f2(X(0.04)) + '" y2="' + t.f2(Y(END + 0.04 * g.slope)) + '" stroke-width="2" ' +
          (g.dash ? 'stroke-dasharray="' + g.dash + '" ' : "") + ink("stroke", g.hex) + "/>");
        out.push('<circle r="4.2" cx="' + t.f2(X(v.rho)) + '" cy="' + t.f2(Y(END + g.slope * v.rho)) + '" ' + ink("fill", g.hex) + "/>");
      });
      out.push(text("lab", X(0.0335), Y(1.3701), vi ? GAS[0].vi : GAS[0].en, "end"));
      out.push(text("lab", X(0.049), Y(1.3671), vi ? GAS[1].vi : GAS[1].en, "end"));
      out.push(text("lab", X(0.049), Y(1.3655), vi ? GAS[2].vi : GAS[2].en, "end"));
      return out.join("");
    }
  };
})());
