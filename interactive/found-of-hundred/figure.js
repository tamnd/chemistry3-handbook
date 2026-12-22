/* F3, chapter 8: how many of 100 experiments see a real gap. Left: the plan as a point, with the rule 16 (s/gap)^2 as a line. Right: 100 experiments. */
chbFigure("found-of-hundred", (function () {
  var W = 400, H = 216, GAP = "#5B3E8C", OTHER = "#8A5A00", X0 = 38, X1 = 200, Y0 = 172, Y1 = 14;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }
  function logGamma(z) {
    var c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
    var s = 1.000000000190015, a = z + 5.5;
    c.forEach(function (k, i) { s += k / (z + i + 1); });
    return (z + 0.5) * Math.log(a) - a + Math.log(2.5066282746310005 * s / z);
  }
  /* The chance of a ratio beyond t to either side: the area of Student's curve, with t = sqrt(nu) tan(angle). */
  function chance(t, nu) {
    var steps = 400, end = Math.atan(t / Math.sqrt(nu)), h = end / steps, s = 0, i;
    for (i = 0; i <= steps; i++) s += (i === 0 || i === steps ? 1 : i % 2 ? 4 : 2) * Math.pow(Math.cos(i * h), nu - 1);
    return 1 - 2 * Math.exp(logGamma((nu + 1) / 2) - logGamma(nu / 2)) / Math.sqrt(Math.PI) * s * h / 3;
  }
  function limit(nu) {
    var a = 1.9, b = 5, i, c;
    for (i = 0; i < 40; i++) { c = (a + b) / 2; if (chance(c, nu) > 0.05) a = c; else b = c; }
    return a;
  }
  /* The share of the bell below z. */
  function below(z) {
    var h = Math.min(Math.abs(z), 8) / 200, s = 0, i;
    for (i = 0; i <= 200; i++) s += (i === 0 || i === 200 ? 1 : i % 2 ? 4 : 2) * Math.exp(-i * i * h * h / 2);
    s *= h / 3 / Math.sqrt(2 * Math.PI);
    return z < 0 ? 0.5 - s : 0.5 + s;
  }
  function found(n, gap) {
    var nu = 2 * n - 2, shift = gap * Math.sqrt(n / 2), top = limit(nu), s = 0, step = 0.01, r, k;
    var front = Math.log(2) + nu / 2 * Math.log(nu / 2) - logGamma(nu / 2);
    for (k = 1; k < 300; k++) {
      r = k * step;
      s += Math.exp(front + (nu - 1) * Math.log(r) - nu * r * r / 2) * step * (below(shift - top * r) + below(-shift - top * r));
    }
    return s;
  }
  function X(g) { return X0 + (X1 - X0) * g / 2.1; }
  function Y(n) { return Y0 - (Y0 - Y1) * Math.log(n / 2) / Math.log(64); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = found(v.n, v.gap);
      return { found: Math.round(100 * p), all: 2 * v.n, say: v.gap === 0 ? "nothing" : p < 0.5 ? "miss" : p < 0.8 ? "risky" : p < 0.95 ? "enough" : "plenty" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, g, path = "", hit;
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      for (k = 0; k <= 2; k += 0.5) out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y0 + '" x2="' + t.f2(X(k)) + '" y2="' + (Y0 + 5) + '"/>', text("num", X(k), Y0 + 19, t.num(k, k % 1 ? 1 : 0)));
      for (k = 2; k <= 128; k *= 2) out.push('<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(Y(k)) + '" x2="' + X0 + '" y2="' + t.f2(Y(k)) + '"/>', text("num", X0 - 8, Y(k) + 4, t.num(k, 0), "end"));
      for (g = 0.36; g <= 2.05; g += 0.05) path += (path ? "L" : "M") + t.f2(X(g)) + " " + t.f2(Y(16 / (g * g)));
      out.push('<path fill="none" stroke-width="1.6" stroke-dasharray="4 3" d="' + path + '" style="' + ink("stroke", GAP) + '"/>');
      out.push(text("num", X(1.2), Y(34), "16 (s/x)\u00b2", "start"), text("num", (X0 + X1) / 2, Y0 + 35, "x = (x\u0304\u2082 \u2212 x\u0304\u2081)/s"), text("num", X0 + 7, Y1 + 4, "N", "start"));
      out.push(dot(X(v.gap), Y(v.n), 5.5, OTHER));
      for (k = 0; k < 100; k++) {
        hit = k < m.found;
        out.push('<rect x="' + (232 + 16 * (k % 10)) + '" y="' + (150 - 15 * Math.floor(k / 10)) + '" width="13" height="12" stroke-width="0.8" fill-opacity="' + (hit ? 0.9 : 0.08) + '" style="' + ink("fill", OTHER) + ";" + ink("stroke", OTHER) + '"/>');
      }
      out.push(text("num", 310, 180, "P &lt; " + t.num(0.05, 2) + ": " + t.num(m.found, 0)));
      return out.join("");
    },
  };
})());
