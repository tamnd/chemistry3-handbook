/* P3, chapter 13: the misses of the 28 points of 1923 while the heat of formation of ammonia moves; see figure.yaml. */
chbFigure("enthalpy-that-fits", (function () {
  var W = 420, H = 270, X0 = 46, X1 = 400, Y0 = 220, Y1 = 26;
  // the points in the order of the table: temperature in °C and pressure in atm
  var TS = [325, 350, 350, 350, 375, 375, 375, 375, 400, 400, 400, 400, 425, 425, 425, 425, 450, 450, 450, 450, 475, 475, 475, 475, 500, 500, 500, 500];
  var PS = [10, 10, 30, 50, 10, 30, 50, 100, 10, 30, 50, 100, 10, 30, 50, 100, 10, 30, 50, 100, 10, 30, 50, 100, 10, 30, 50, 100];
  // the misses in percent for shifts of 0, 0.35 and 0.70 kJ/mol; between them a parabola
  var REAL = [
    [7.195, 7.257, 5.154, 4.434, 7.064, 5.98, 5.654, 2.722, 5.252, 5.714, 5.602, 3.832, 5.775, 6.216, 5.534, 3.106, 7.712, 5.715, 4.498, 2.372, 2.797, 3.83, 4.658, 3.304, 5.409, 4.704, 4.803, 3.391],
    [1.296, 1.223, 0.352, 0.324, 1.011, 0.887, 1.168, -0.763, -0.657, 0.479, 0.875, -0.004, -0.076, 0.882, 0.649, -0.953, 1.87, 0.393, -0.431, -1.846, -2.653, -1.365, -0.313, -1.084, -0.043, -0.473, -0.167, -1.082],
    [-4.344, -4.521, -4.309, -3.71, -4.735, -4.025, -3.204, -4.209, -6.258, -4.547, -3.704, -3.771, -5.621, -4.224, -4.063, -4.917, -3.668, -4.691, -5.168, -5.945, -7.822, -6.323, -5.08, -5.332, -5.22, -5.411, -4.927, -5.399],
  ];
  var IDEAL = [
    [6.458, 6.581, 3.273, 1.481, 6.443, 4.22, 2.856, -2.203, 4.689, 4.084, 2.988, -0.884, 5.251, 4.692, 3.092, -1.318, 7.216, 4.299, 2.233, -1.774, 2.356, 2.53, 2.531, -0.647, 4.987, 3.475, 2.801, -0.347],
    [0.598, 0.584, -1.45, -2.531, 0.425, -0.793, -1.524, -5.56, -1.189, -1.074, -1.631, -4.575, -0.572, -0.569, -1.688, -5.226, 1.401, -0.954, -2.594, -5.839, -3.071, -2.602, -2.344, -4.881, -0.444, -1.642, -2.078, -4.669],
    [-5.004, -5.125, -6.035, -6.467, -5.288, -5.628, -5.791, -8.875, -6.761, -6.026, -6.105, -8.197, -6.089, -5.604, -6.297, -9.04, -4.112, -5.972, -7.234, -9.788, -8.218, -7.499, -7.018, -8.979, -5.601, -6.524, -6.75, -8.841],
  ];
  var INK = { 10: "#1D4ED8", 30: "#0F6868", 50: "#B45309", 100: "#BE123C" }, STEP = { 10: -4.5, 30: -1.5, 50: 1.5, 100: 4.5 };
  function miss(v, i) {
    var a = v.gas ? REAL : IDEAL, s = v.d / 0.35;
    return a[0][i] * (1 - s) * (2 - s) / 2 + a[1][i] * s * (2 - s) + a[2][i] * s * (s - 1) / 2;
  }
  function mean(v, p) {
    var s = 0, n = 0;
    PS.forEach(function (q, i) { if (!p || q === p) { s += miss(v, i); n++; } });
    return s / n;
  }
  function X(t) { return X0 + (X1 - X0) * (t - 315) / 195; }
  function Y(m) { return Y0 - (Y0 - Y1) * (m + 10) / 20; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function seg(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = mean(v, 0), walk = mean(v, 10) - mean(v, 100);
      return { h: -45.9 + v.d, mean: m, walk: walk, say: !v.gas ? "walk" : m > 1.5 ? "high" : m < -1.5 ? "low" : "fit" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [-10, -5, 0, 5, 10].forEach(function (y) { out.push(seg(y ? "grid" : "axis", X0, Y(y), X1, Y(y)), text("num", X0 - 6, Y(y) + 4, t.num(y, 0), "end")); });
      out.push(seg("axis", X0, Y0, X1, Y0), seg("axis", X0, Y0, X0, Y1 - 4), seg("ref", X0, Y(m.mean), X1, Y(m.mean)));
      [325, 350, 375, 400, 425, 450, 475, 500].forEach(function (s) { out.push(text("num", X(s), Y0 + 15, String(s))); });
      out.push(text("lab", 8, 14, vi ? "độ lệch, phần trăm" : "miss, percent", "start"), text("lab", X1, Y0 + 31, vi ? "nhiệt độ, °C" : "temperature, °C", "end"));
      TS.forEach(function (s, i) { out.push('<circle r="4" ' + ink("fill", INK[PS[i]]) + ' cx="' + t.f2(X(s + STEP[PS[i]])) + '" cy="' + t.f2(Y(miss(v, i))) + '"/>'); });
      [10, 30, 50, 100].forEach(function (p, i) { out.push('<circle r="4" ' + ink("fill", INK[p]) + ' cx="' + (56 + 60 * i) + '" cy="' + (Y0 + 38) + '"/>', text("num", 64 + 60 * i, Y0 + 42, p + " atm", "start")); });
      return out.join("");
    },
  };
})());
