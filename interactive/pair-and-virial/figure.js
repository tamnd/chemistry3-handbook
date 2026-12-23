/* P3, chapter 8: the function under the integral of B for two nitrogen molecules, and B against the temperature. The pair has the energy of Lennard-Jones
   with 97 K and 0.372 nm. See figure.yaml. */
chbFigure("pair-and-virial", (function () {
  var W = 470, H = 290, Y0 = 246, Y1 = 38, DEPTH = 97, SIZE = 0.372, TURN = 2 * Math.PI * 602.214, STEP = 0.001;
  var DATA = [[120, -113.9], [140, -83.3], [170, -54.7], [200, -35.6], [250, -16.4], [300, -4.4], [350, 3.6], [400, 9.3], [500, 16.8], [600, 21.4], [700, 24.4], [800, 26.5], [900, 28.1], [1000, 29.2]], CURVE = [];

  function pair(r) { var x = Math.pow(SIZE / r, 6); return 4 * DEPTH * (x * x - x); }
  function f(r, T) { return (Math.exp(-pair(r) / T) - 1) * r * r; }
  function parts(T) {                                  // in cm3/mol: what the pull takes away and what the push adds
    var pull = 0, push = 0, r, g;
    for (r = STEP / 2; r < 4; r += STEP) { g = f(r, T) * STEP * TURN; if (g > 0) pull -= g; else push -= g; }
    return [pull - TURN * 4 * DEPTH * Math.pow(SIZE, 6) / (3 * 64) / T, push];
  }
  function X(r) { return 44 + 170 * (r - 0.2) / 0.8; }
  function Y(g) { return 142 - 104 * g / 0.25; }
  function A(T) { return 284 + 170 * T / 1000; }
  function B(b) { return Y0 - (Y0 - Y1) * (b + 130) / 180; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  for (var k = 0; k <= 44; k++) { var T0 = 115 + 885 * k * k / 1936, q0 = parts(T0); CURVE.push([T0, q0[0] + q0[1]]); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = parts(v.t), b = q[0] + q[1];
      return { b: b, pull: q[0], push: q[1], say: Math.abs(b) < 1.5 ? "even" : b < 0 ? "pull" : "push" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, r, line = [], up = [], down = [];
      for (k = 0; k <= 400; k++) {
        r = 0.2 + 0.002 * k;
        var g = f(r, v.t), p = t.f2(X(r)) + "," + t.f2(Y(Math.min(g, 0.245)));
        line.push(p); (g > 0 ? up : down).push(p);
      }
      if (up.length) out.push('<polygon stroke="none" style="fill:#1d4ed8;fill-opacity:0.3" points="' + up.join(" ") + " " + X(1) + "," + Y(0) + " " + up[0].split(",")[0] + "," + Y(0) + '"/>');
      out.push('<polygon stroke="none" style="fill:#be123c;fill-opacity:0.3" points="' + X(0.2) + "," + Y(0) + " " + down.join(" ") + " " + down[down.length - 1].split(",")[0] + "," + Y(0) + '"/>');
      out.push('<line class="axis" x1="' + X(0.2) + '" y1="' + Y0 + '" x2="' + X(1) + '" y2="' + Y0 + '"/><line class="axis" x1="' + X(0.2) + '" y1="' + Y1 + '" x2="' + X(0.2) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X(0.2) + '" y1="' + Y(0) + '" x2="' + X(1) + '" y2="' + Y(0) + '"/>', text("num", X(0.2) - 6, Y(0) + 3.5, "0", "end"));
      [0.4, 0.6, 0.8, 1].forEach(function (d) { out.push('<line class="tick" x1="' + t.f2(X(d)) + '" y1="' + Y0 + '" x2="' + t.f2(X(d)) + '" y2="' + (Y0 + 4) + '"/>', text("num", X(d), Y0 + 16, t.num(d, 1))); });
      out.push('<polyline fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="2" points="' + line.join(" ") + '"/>');
      out.push('<text class="lab" style="fill:#1d4ed8" x="' + t.f2(X(0.62)) + '" y="' + t.f2(Y(0) - 22) + '">' + (vi ? "hút" : "pull") + "</text>");
      out.push('<text class="lab" style="fill:#be123c" x="' + t.f2(X(0.42)) + '" y="' + t.f2(Y(0) + 40) + '">' + (vi ? "đẩy" : "push") + "</text>");
      out.push('<line class="axis" x1="' + A(0) + '" y1="' + Y0 + '" x2="' + A(1000) + '" y2="' + Y0 + '"/><line class="axis" x1="' + A(0) + '" y1="' + Y1 + '" x2="' + A(0) + '" y2="' + Y0 + '"/>');
      [-100, -50, 0, 50].forEach(function (b) { out.push('<line class="grid" x1="' + A(0) + '" y1="' + t.f2(B(b)) + '" x2="' + A(1000) + '" y2="' + t.f2(B(b)) + '"/>', text("num", A(0) - 6, B(b) + 3.5, String(b).replace("-", "−"), "end")); });
      out.push('<line class="axis" x1="' + A(0) + '" y1="' + t.f2(B(0)) + '" x2="' + A(1000) + '" y2="' + t.f2(B(0)) + '"/>');
      [0, 500, 1000].forEach(function (T) { out.push('<line class="tick" x1="' + A(T) + '" y1="' + Y0 + '" x2="' + A(T) + '" y2="' + (Y0 + 4) + '"/>', text("num", A(T), Y0 + 16, T)); });
      out.push('<polyline fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="2" points="' + CURVE.map(function (q) { return t.f2(A(q[0])) + "," + t.f2(B(q[1])); }).join(" ") + '"/>');
      DATA.forEach(function (q) { out.push('<circle style="fill:#6b7280" cx="' + t.f2(A(q[0])) + '" cy="' + t.f2(B(q[1])) + '" r="3"/>'); });
      out.push('<circle style="fill:#b45309" cx="' + t.f2(A(v.t)) + '" cy="' + t.f2(B(m.b)) + '" r="6.5"/>');
      out.push(text("lab", 6, 20, '(e<tspan dy="-5" font-size="9">−<tspan class="it">E</tspan>/<tspan class="it">kT</tspan></tspan><tspan dy="5"> − 1) </tspan><tspan class="it">r</tspan>²', "start"));
      out.push(text("lab", 250, 20, '<tspan class="it">B</tspan>, cm³/mol', "start"));
      out.push(text("lab", X(1), Y0 + 34, vi ? "khoảng cách, nm" : "distance, nm", "end"), text("lab", A(1000), Y0 + 34, vi ? "nhiệt độ, K" : "temperature, K", "end"));
      return out.join("");
    },
  };
})());
