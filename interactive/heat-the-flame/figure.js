/* A3, chapter 6: the share of excited atoms of sodium, calcium or zinc against the temperature; see figure.yaml. */
chbFigure("heat-the-flame", (function () {
  var HC = 6.62607015e-34 * 299792458 / 1e-9, KB = 1.380649e-23;       // J nm and J/K
  var LINES = [
    { en: "sodium", vi: "natri", nm: 589.2935, ink: "#A16207" },
    { en: "calcium", vi: "calcium", nm: 422.673, ink: "#0F6868" },
    { en: "zinc", vi: "kẽm", nm: 213.856, ink: "#1D4ED8" }];
  var X0 = 48, X1 = 244, Y0 = 188, Y1 = 26, LOW = -20, UP = "⁰¹²³⁴⁵⁶⁷⁸⁹";

  function share(nm, kelvin) {
    var b = 3 * Math.exp(-HC / nm / (KB * kelvin));
    return b / (1 + b);
  }
  function power(nm, kelvin) { return Math.log(share(nm, kelvin)) / Math.LN10; }
  function PX(kelvin) { return X0 + (X1 - X0) * (kelvin - 1500) / 6500; }
  function PY(p) { return Y1 + (Y0 - Y1) * p / LOW; }
  function high(n) { return String(n).split("").map(function (d) { return UP[+d]; }).join(""); }
  function oneIn(p) {                 // the number of atoms for one that glows, with one digit
    var n = Math.floor(-p), m = Math.round(Math.pow(10, -p - n));
    if (m === 10) { m = 1; n += 1; }
    if (n < 4) return String(m * Math.pow(10, n));
    return (m === 1 ? "" : m + " × ") + "10" + high(n);
  }

  return {
    view: "0 0 400 230",
    model: function (v) {
      var s = share(LINES[v.metal - 1].nm, v.kelvin);
      return { power: Math.round(10 * Math.log(s) / Math.LN10) / 10, lit: Math.round(100 * s), say: s < 1e-9 ? "none" : s < 0.005 ? "few" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", me = LINES[v.metal - 1], p = power(me.nm, v.kelvin), out = ['<rect class="bg" x="0" y="0" width="400" height="230"/>'], k;
      for (k = 0; k >= LOW; k -= 4) {
        out.push('<path d="M' + X0 + " " + t.f2(PY(k)) + "H" + X1 + '" stroke="#CBD5E1" stroke-width="0.6" fill="none"/>');
        out.push('<text class="num" x="' + (X0 - 5) + '" y="' + t.f2(PY(k) + 3) + '" text-anchor="end">' + (k ? "10⁻" + high(-k) : "1") + "</text>");
      }
      [2000, 4000, 6000, 8000].forEach(function (x) {
        out.push('<text class="num" x="' + t.f2(PX(x)) + '" y="202" text-anchor="middle">' + x + "</text>");
      });
      [[2500, "flame", "ngọn lửa"], [7000, "plasma", "plasma"]].forEach(function (x) {
        out.push('<path class="ref" d="M' + t.f2(PX(x[0])) + " " + Y1 + "V" + Y0 + '"/>');
        out.push('<text class="num" x="' + t.f2(PX(x[0])) + '" y="' + (Y1 - 5) + '" text-anchor="middle">' + (vi ? x[2] : x[1]) + "</text>");
      });
      LINES.forEach(function (l) {
        var d = [], x;
        for (x = 1500; x <= 8000; x += 100) d.push(t.f2(PX(x)) + " " + t.f2(PY(power(l.nm, x))));
        out.push('<path d="M' + d.join("L") + '" fill="none" stroke="' + (l === me ? l.ink : "#94A3B8") + '" stroke-width="' + (l === me ? 2.4 : 1.1) + '"/>');
      });
      out.push('<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>');
      out.push('<circle cx="' + t.f2(PX(v.kelvin)) + '" cy="' + t.f2(PY(p)) + '" r="4" fill="' + me.ink + '" stroke="#FFFFFF"/>');
      out.push('<text class="num" x="' + (X0 + X1) / 2 + '" y="220" text-anchor="middle">' + (vi ? "nhiệt độ, K" : "temperature, K") + "</text>");
      out.push('<text class="num" x="262" y="22">' + (vi ? me.vi : me.en) + (vi ? " ở " : " at ") + v.kelvin + " K</text>");
      out.push('<text class="num" x="262" y="38">' + (vi ? "1 trong " : "1 in ") + oneIn(p) + (vi ? " nguyên tử" : " atoms") + "</text>");
      out.push('<text class="num" x="262" y="54">' + (vi ? "bị kích thích" : "is excited") + "</text>");
      for (k = 0; k < 100; k++) {
        out.push('<circle cx="' + (268 + 12 * (k % 10)) + '" cy="' + (76 + 12 * Math.floor(k / 10)) + '" r="4" fill="' + ((37 * k + 11) % 100 < m.lit ? "#FACC15" : "#E2E8F0") + '" stroke="' + me.ink + '" stroke-width="0.8"/>');
      }
      out.push('<text class="num" x="262" y="208">' + (vi ? "trong 100 nguyên tử: " : "of 100 atoms: ") + m.lit + "</text>");
      return out.join("");
    },
  };
})());
