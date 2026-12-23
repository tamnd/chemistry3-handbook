/* A1, chapter 10: a band of light on the spectrum of methylene blue, and the line that it gives; see figure.yaml. */
chbFigure("slit-slider", (function () {
  // the coefficients of data/A1/methylene-blue in L/(mol cm), from 620 nm to 720 nm in steps of 2 nm
  var EPS = [
    39384, 39694, 39847, 40321, 40968, 41725, 42960, 44176, 46129, 47803, 49754, 51895, 54622, 57263, 60272, 62654, 66008,
    68935, 73230, 70273, 71547, 73004, 74028, 74014, 73044, 71089, 67725, 63368, 57423, 50928, 44792, 38591, 31941, 27209,
    22710, 18448, 14973, 12227, 9865, 7947, 6511, 5331, 4303, 3670, 2866, 2406, 2103, 1750, 1389, 1297, 1028];
  var W = 400, H = 200, FIRST = 620, LAST = 720, L0 = 12, L1 = 188, BASE = 170, TOP = 26, R0 = 232, R1 = 376, N = 400;

  function eps(nm) {
    var x = (nm - FIRST) / 2, k = Math.min(Math.floor(x), EPS.length - 2);
    return EPS[k] + (x - k) * (EPS[k + 1] - EPS[k]);
  }
  function reading(v, a) {       // the mean of the light over the band, for the absorbance a at its middle
    var sum = 0, k, light, mid = eps(v.middle);
    for (k = 0; k <= N; k++) {
      light = Math.pow(10, -a * eps(v.middle - v.wide / 2 + v.wide * k / N) / mid);
      sum += k === 0 || k === N ? light / 2 : light;
    }
    return -Math.log(sum / N) / Math.LN10;
  }
  function round(x) { return Math.round(x * 1000) / 1000; }
  function nmX(nm) { return L0 + (L1 - L0) * (nm - FIRST) / (LAST - FIRST); }
  function epsY(e) { return BASE - (BASE - TOP) * e / 80000; }
  function RX(a) { return R0 + (R1 - R0) * a / 2; }
  function RY(a) { return BASE - (BASE - TOP) * a / 2.1; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var two = reading(v, 2);
      return { one: round(reading(v, 1)), two: round(two), say: two > 1.94 ? "straight" : "bends" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", a = v.middle - v.wide / 2, line = [], k;
      out.push('<rect x="' + t.f2(nmX(a)) + '" y="' + TOP + '" width="' + t.f2(nmX(a + v.wide) - nmX(a)) + '" height="' + (BASE - TOP) + '" fill="#E11D48" fill-opacity="0.22"/>');
      for (k = 0; k < EPS.length; k++) line.push(t.f2(nmX(FIRST + 2 * k)) + " " + t.f2(epsY(EPS[k])));
      out.push('<path class="path" d="M' + line.join("L") + '"/>');
      out.push('<path class="axis" d="M' + L0 + " " + BASE + "H" + L1 + '"/>');
      [620, 640, 660, 680, 700].forEach(function (nm) {
        out.push('<text class="num" x="' + t.f2(nmX(nm)) + '" y="184" text-anchor="' + (nm === 620 ? "start" : "middle") + '">' + nm + "</text>");
      });
      out.push('<text class="num" x="' + L1 + '" y="184" text-anchor="end">nm</text>');
      out.push('<text class="num" x="' + L0 + '" y="13">' + (vi ? "phần thuốc nhuộm hấp thụ" : "what the dye takes") + "</text>");
      out.push('<path class="axis" d="M' + R0 + " " + TOP + "V" + BASE + "H" + R1 + '"/>');
      out.push('<path class="ref" d="M' + RX(0) + " " + t.f2(RY(0)) + "L" + RX(2) + " " + t.f2(RY(2)) + '"/>');
      line = [];
      for (k = 0; k <= 20; k++) line.push(t.f2(RX(k / 10)) + " " + t.f2(RY(reading(v, k / 10))));
      out.push('<path class="path" d="M' + line.join("L") + '"/>');
      out.push('<circle class="dot-a" cx="' + RX(2) + '" cy="' + t.f2(RY(m.two)) + '" r="3.5"/>');
      [0, 1, 2].forEach(function (x) {
        out.push('<text class="num" x="' + RX(x) + '" y="184" text-anchor="middle">' + x + "</text>");
        out.push('<text class="num" x="' + (R0 - 5) + '" y="' + t.f2(RY(x) + 3) + '" text-anchor="end">' + x + "</text>");
      });
      out.push('<text class="num" x="' + (R0 - 5) + '" y="13">' + (vi ? "số đọc" : "reading") + "</text>");
      out.push('<text class="num" x="' + R1 + '" y="197" text-anchor="end">' + (vi ? "độ hấp thụ thật" : "true absorbance") + "</text>");
      return out.join("");
    },
  };
})());
