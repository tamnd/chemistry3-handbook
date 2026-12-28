/* P10, Chapter 4: the doubt of a count in percent against the number of clicks; you choose the rate and the time; see figure.yaml. Both axes go in powers of ten. */
chbFigure("longer-is-surer", (function () {
  var X0 = 62, X1 = 422, Y0 = 266, Y1 = 38, SUP = ["1", "10", "100", "1000", "10,000", "100,000"], PER = ["0.1", "1", "10", "100"];
  function px(n) { return X0 + (X1 - X0) * Math.log(n) / Math.LN10 / 5.5; }
  function py(p) { return Y0 - (Y0 - Y1) * (Math.log(p) / Math.LN10 + 1) / 3; }
  return {
    view: "0 0 440 320",
    model: function (v) {
      var n = v.rate * v.time, p = 100 / Math.sqrt(n);
      return { n: n, root: Math.sqrt(n), percent: p, each: Math.sqrt(n) / v.time, say: p >= 20 ? "rough" : p > 3 ? "middle" : p > 1 ? "good" : "fine" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = "", k, x, y, w;
      for (k = 0; k < 6; k++) {
        x = t.f2(px(Math.pow(10, k)));
        w = vi ? SUP[k].replace(",", ".") : SUP[k];
        out += '<line x1="' + x + '" y1="' + Y0 + '" x2="' + x + '" y2="' + Y1 + '" stroke="#D1D5DB" stroke-width="1"/><text class="lab" x="' + x + '" y="' + (Y0 + 18) + '" text-anchor="middle">' + w + "</text>";
      }
      for (k = 0; k < 4; k++) {
        y = py(Math.pow(10, k - 1));
        w = vi ? PER[k].replace(".", ",") : PER[k];
        out += '<line x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + X1 + '" y2="' + t.f2(y) + '" stroke="#D1D5DB" stroke-width="1"/><text class="lab" x="' + (X0 - 6) + '" y="' + t.f2(y + 4) + '" text-anchor="end">' + w + " %</text>";
      }
      out += '<line x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '" stroke="#374151" stroke-width="1.6"/><line x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '" stroke="#374151" stroke-width="1.6"/>';
      out += '<line x1="' + t.f2(px(1)) + '" y1="' + t.f2(py(100)) + '" x2="' + t.f2(px(3e5)) + '" y2="' + t.f2(py(100 / Math.sqrt(3e5))) + '" stroke="#0F6868" stroke-width="2.6"/>';
      x = px(m.n); y = py(m.percent);
      out += '<path d="M' + X0 + " " + t.f2(y) + "H" + t.f2(x) + "V" + Y0 + '" fill="none" stroke="#B45309" stroke-width="1.6" stroke-dasharray="4 3"/>';
      out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6.5" fill="#B45309" stroke="#ffffff" stroke-width="1.4"/>';
      out += '<text class="lab" x="' + X0 + '" y="22" text-anchor="start">' + (vi ? "độ không chắc, phần trăm của số đếm" : "doubt, in percent of the count") + "</text>";
      out += '<text class="lab" x="' + ((X0 + X1) / 2) + '" y="308" text-anchor="middle">' + (vi ? "số đếm" : "clicks") + "</text>";
      return '<rect class="bg" x="0" y="0" width="440" height="320"/>' + out;
    },
  };
})());
