/* P9, chapter 7: the band of the taker slides under the glow of the giver; see figure.yaml. */
chbFigure("slide-the-taker", (function () {
  var W = 460, H = 290, X0 = 20, X1 = 444, FOOT = 230, TOP = 48, LEFT = 380, RIGHT = 700, GIVER = "#1D4ED8", TAKER = "#A16207", BEST = 2382342662860000.0;
  // Heights every 2 nm: the glow of mTurquoise2 from 442 nm, the band of mVenus from 352 nm.
  var GLOW = [0.013,0.016,0.022,0.031,0.045,0.068,0.101,0.152,0.224,0.314,0.431,0.56,0.696,0.819,0.914,0.974,0.999,0.993,0.957,0.915,0.864,0.817,0.776,0.749,0.738,0.739,0.751,0.768,0.78,0.792,0.795,0.786,0.769,0.736,0.699,0.658,0.615,0.572,0.531,0.494,0.46,0.43,0.403,0.381,0.363,0.346,0.332,0.318,0.306,0.294,0.28,0.267,0.253,0.238,0.224,0.208,0.193,0.18,0.166,0.153,0.141,0.131,0.122,0.113,0.106,0.099,0.093,0.088,0.083,0.079,0.075,0.07,0.067,0.063,0.06,0.056,0.053,0.05,0.046,0.043,0.041,0.038,0.035,0.033,0.03,0.028,0.026,0.025,0.023,0.022,0.021,0.019,0.018,0.018,0.017,0.016,0.015,0.014,0.014,0.013,0.013,0.012,0.012,0.011,0.011];
  var BAND = [0.021,0.022,0.019,0.019,0.019,0.019,0.019,0.017,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.015,0.013,0.009,0.016,0.019,0.019,0.019,0.019,0.019,0.019,0.019,0.021,0.022,0.022,0.024,0.025,0.027,0.028,0.029,0.032,0.035,0.039,0.043,0.049,0.054,0.061,0.066,0.073,0.08,0.089,0.098,0.11,0.121,0.137,0.157,0.181,0.208,0.237,0.267,0.295,0.318,0.335,0.347,0.355,0.363,0.374,0.39,0.41,0.441,0.479,0.531,0.597,0.676,0.767,0.86,0.942,0.991,0.992,0.94,0.836,0.696,0.553,0.419,0.305,0.216,0.146,0.1,0.067,0.044,0.03,0.021,0.014,0.01,0.008,0.006,0.005,0.002,0.001,0.001,0.001,0.001,0.001,0.001,0.001,0.001,0.001,0.001,0.001,0.001];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function X(w) { return X0 + (X1 - X0) * (w - LEFT) / (RIGHT - LEFT); }
  function Y(h) { return FOOT - (FOOT - TOP) * h; }
  function band(i) { return i >= 0 && i < BAND.length ? BAND[i] : 0; }
  function overlap(shift) {
    var top = 0, all = 0, k, w;
    for (k = 0; k < GLOW.length; k++) { w = 442 + 2 * k; top += GLOW[k] * band(Math.round((w - shift - 352) / 2)) * w * w * w * w; all += GLOW[k]; }
    return 104000 * top / all;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var j = overlap(v.shift);
      return { j: j / 1e15, r0: 0.02108 * Math.pow(2 / 3 * 0.93 / Math.pow(1.33, 4) * j, 1 / 6), say: j >= 0.95 * BEST ? "best" : v.shift < 0 ? "blue" : "red" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = "", b = "", room = "", k, w, h;
      for (k = 0; k < GLOW.length; k++) {
        w = 442 + 2 * k; h = Math.min(GLOW[k], band(Math.round((w - v.shift - 352) / 2)));
        a += (k ? "L" : "M") + t.f2(X(w)) + " " + t.f2(Y(GLOW[k])); room += "L" + t.f2(X(w)) + " " + t.f2(Y(h));
      }
      BAND.forEach(function (q, i) { var u = 352 + 2 * i + v.shift; if (u >= LEFT && u <= RIGHT) b += (b ? "L" : "M") + t.f2(X(u)) + " " + t.f2(Y(q)); });
      out += '<path d="M' + t.f2(X(442)) + " " + FOOT + room + "L" + t.f2(X(650)) + " " + FOOT + 'z" style="fill:var(--ink, #1a1a1a);fill-opacity:0.2"/>';
      out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + FOOT + '" y2="' + FOOT + '"/>';
      [400, 450, 500, 550, 600, 650, 700].forEach(function (g) { out += '<line class="axis" x1="' + t.f2(X(g)) + '" x2="' + t.f2(X(g)) + '" y1="' + FOOT + '" y2="' + (FOOT + 4) + '"/>' + text("num", Math.min(X(g), X1 - 6), FOOT + 18, g); });
      out += '<path d="' + a + '" style="fill:none;stroke:' + ink(GIVER) + ';stroke-width:2.6"/><path d="' + b + '" style="fill:none;stroke:' + ink(TAKER) + ';stroke-width:1.6"/>';
      out += text("lab", X0, 20, vi ? "phổ phát quang của chất cho" : "glow of the giver", "start", GIVER) + text("lab", X1, 20, vi ? "dải hấp thụ của chất nhận" : "band of the taker", "end", TAKER);
      return out + text("lab", (X0 + X1) / 2, FOOT + 44, vi ? "bước sóng, nm" : "wavelength, nm");
    }
  };
})());
