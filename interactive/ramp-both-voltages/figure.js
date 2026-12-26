/* A3, chapter 10: three ions between four rods while both voltages go up together. See figure.yaml. */
chbFigure("ramp-both-voltages", (function () {

  var W = 460, H = 330, X0 = 60, LONG = 300, HIGH = 104, TOP = [30, 178], SWINGS = 14, STEPS = 60, INK = "#334155";
  var U_KG = 1.66053906660e-27, E = 1.602176634e-19, R0 = 4e-3, FREQ = 1.5e6, RATIO = 0.160;       // kg, C, m, Hz, U through V
  var IONS = [[138.0662, "138", "#B45309", "7 4"], [195.0877, "195", "#1D4ED8", ""], [250, "250", "#86198F", "2 4"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }

  // One step of the motion x'' = -(a - 2 q cos 2s) x, by the way of Runge and Kutta.
  function step(p, s, h, a, q) {
    function acc(s, x) { return -(a - 2 * q * Math.cos(2 * s)) * x; }
    var x = p[0], v = p[1], k1 = acc(s, x), v2 = v + h / 2 * k1, k2 = acc(s + h / 2, x + h / 2 * v), v3 = v + h / 2 * k2;
    var k3 = acc(s + h / 2, x + h / 2 * v2), v4 = v + h * k3, k4 = acc(s + h, x + h * v3);
    return [x + h / 6 * (v + 2 * v2 + 2 * v3 + v4), v + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)];
  }
  function path(mz, volt) {
    var k = 4 * E / (mz * U_KG * R0 * R0 * Math.pow(2 * Math.PI * FREQ, 2)), q = k * volt, a = 2 * k * RATIO * volt;
    var h = Math.PI / STEPS, s = 0.25 * Math.PI, x = [0.05, 0], y = [0.05, 0], out = [[0, 0.05, 0.05]], i;
    for (i = 1; i <= SWINGS * STEPS; i++) {
      x = step(x, s, h, a, q);
      y = step(y, s, h, -a, -q);
      s += h;
      out.push([i / STEPS, x[0], y[0]]);
      if (Math.abs(x[0]) >= 1 || Math.abs(y[0]) >= 1) return { way: out, stays: false, side: Math.abs(x[0]) >= 1 ? 1 : 2 };
    }
    return { way: out, stays: true, side: 0 };
  }
  function X(t) { return X0 + LONG * t / SWINGS; }
  function Y(k, u) { return TOP[k] + HIGH / 2 - HIGH / 2.5 * Math.min(Math.max(u, -1.05), 1.05); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ways = IONS.map(function (ion) { return path(ion[0], v.volt); });
      var left = IONS.filter(function (ion, i) { return ways[i].stays; }).map(function (ion) { return "only" + ion[1]; });
      return { steady: RATIO * v.volt, middle: 195.0877 * v.volt / 507.2, ways: ways, say: left.length === 1 ? left[0] : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i, n;
      var names = vi ? ["trái hay phải", "trên hay dưới"] : ["left or right", "up or down"];
      for (k = 0; k < 2; k++) {
        for (i = -1; i < 2; i += 2)
          out.push('<rect fill-opacity="0.45" ' + ink("fill", "#94A3B8") + ' x="' + X0 + '" y="' + (i > 0 ? TOP[k] : Y(k, -1)).toFixed(1) + '" width="' + LONG + '" height="' + (Y(k, 1) - TOP[k]).toFixed(1) + '"/>');
        out.push('<path fill="none" stroke-width="1" ' + ink("stroke", INK) + ' d="M' + X0 + " " + TOP[k] + "V" + (TOP[k] + HIGH) + "H" + (X0 + LONG) + '"/>');
        out.push(text("lab", X0, TOP[k] - 8, names[k], "start"), text("num", X0 - 8, Y(k, 1) + 1, vi ? "thanh" : "rod", "end"), text("num", X0 - 8, Y(k, -1) + 7, vi ? "thanh" : "rod", "end"));
      }
      IONS.forEach(function (ion, i) {
        var way = m.ways[i].way, end = way[way.length - 1], side = m.ways[i].side;
        for (k = 0; k < 2; k++) {
          out.push('<path fill="none" stroke-width="' + (ion[3] ? 1.8 : 2) + '" stroke-linejoin="round"' + (ion[3] ? ' stroke-dasharray="' + ion[3] + '"' : "") + " " + ink("stroke", ion[2]) + ' d="M' +
            way.map(function (p) { return X(p[0]).toFixed(1) + " " + Y(k, p[k + 1]).toFixed(1); }).join("L") + '"/>');
          if (side === k + 1) {
            var x = X(end[0]), y = Y(k, end[k + 1]);
            out.push('<path stroke-width="2.2" ' + ink("stroke", ion[2]) + ' d="M' + (x - 5).toFixed(1) + " " + (y - 5).toFixed(1) + "l10 10m0 -10l-10 10" + '"/>');
          }
        }
        out.push('<path fill="none" stroke-width="2.2"' + (ion[3] ? ' stroke-dasharray="' + ion[3] + '"' : "") + " " + ink("stroke", ion[2]) + ' d="M374 ' + (46 + 44 * i) + 'h26"/>');
        out.push(text("num", 408, 50 + 44 * i, ion[1], "start"), text("lab", 374, 66 + 44 * i, m.ways[i].stays ? (vi ? "còn lại" : "stays") : (vi ? "bị mất" : "lost"), "start"));
      });
      for (n = 0; n <= SWINGS; n += 2) out.push(text("num", X(n), TOP[1] + HIGH + 15, String(n)));
      out.push(text("lab", X0 + LONG / 2, TOP[1] + HIGH + 34, vi ? "số lần điện áp dao động" : "swings of the voltage"), text("lab", 374, 316, vi ? "mô hình" : "model", "start"));
      return out.join("");
    },
  };
})());
