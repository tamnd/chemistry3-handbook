/* Q1, chapter 13: the round trip of Hartree and Fock for HeH+ with two functions. The ten integrals are fixed. Each round builds F from P,
   takes the lower solution of the square equation and makes the new P. See figure.yaml. */
chbFigure("walk-the-circle", (function () {

  var W = 460, H = 262, ONE = "#1D4ED8", TWO = "#B45309", BOTH = "#6D28D9";
  var S = 0.450769939493, H11 = -2.65274297135, H12 = -1.34720407934, H22 = -1.73182730781, NUCLEI = 2 / 1.4632;
  var J1 = 1.30715044561, J2 = 0.774607671474, J = 0.605702675492, K = 0.177266794671, A = 0.437278707832, B = 0.311794116193;
  var END_E = -2.860660465695, END_N = 1.529635242571;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dens(a, b) { var n = a * a + b * b + 2 * a * b * S; return [2 * a * a / n, 2 * a * b / n, 2 * b * b / n]; }
  function first(n) {
    // the orbital without a sign change that has n of its two electrons at the helium
    var m = n > 1 ? 2 - n : n, a = 2 - m, b = 2 * S * (1 - m), k = (-b + Math.sqrt(b * b + 4 * a * m)) / (2 * a);
    return n > 1 ? dens(1, k) : dens(k, 1);
  }
  function fock(p) {
    return [H11 + p[0] * J1 / 2 + p[1] * A + p[2] * (J - K / 2), H12 + p[0] * A / 2 + p[2] * B / 2 + p[1] * (3 * K - J) / 2, H22 + p[2] * J2 / 2 + p[1] * B + p[0] * (J - K / 2)];
  }
  function energy(p) { var f = fock(p); return (p[0] * (H11 + f[0]) + 2 * p[1] * (H12 + f[1]) + p[2] * (H22 + f[2])) / 2 + NUCLEI; }
  function next(p) {
    var f = fock(p), a = 1 - S * S, b = f[0] + f[2] - 2 * S * f[1], c = f[0] * f[2] - f[1] * f[1], e = (b - Math.sqrt(b * b - 4 * a * c)) / (2 * a);
    return dens(-(f[1] - e * S), f[0] - e);
  }
  function walk(v) {
    var out = [first(v.start)], i;
    for (i = 0; i < Math.round(v.rounds); i++) out.push(next(out[i]));
    return out;
  }
  function at(p) { return p[0] + p[1] * S; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = walk(v), p = w[w.length - 1], n = at(p), e = energy(p);
      return { at: n, energy: e, say: w.length < 2 ? "start" : Math.abs(n - END_N) < 0.001 ? "rest" : e - END_E < 0.0004 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", w = walk(v), i, y, X = function (r) { return 210 + 28 * r; };
      var up = function (n) { return 112 - 42 * n; }, low = function (e) { return 236 - (e + 2.9) * 78 / 1.6; };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the two atoms: the area of a disc is its part of the cloud
      [[52, m.at, ONE, "He"], [128, 2 - m.at, TWO, "H"]].forEach(function (q) {
        out.push('<circle fill="' + q[2] + '" fill-opacity="0.35" stroke-width="1.4" ' + ink("stroke", q[2]) + ' cx="' + q[0] + '" cy="110" r="' + t.f2(32 * Math.sqrt(Math.max(q[1], 0))) + '"/>');
        out.push('<circle ' + ink("fill", "#111827") + ' cx="' + q[0] + '" cy="110" r="3.5"/>');
        out.push(text("lab", q[0], 178, q[3]), text("num", q[0], 198, t.num(q[1], 3)));
      });
      out.push(text("lab", 90, 30, vi ? "đám mây lúc này" : "the cloud now"));
      // the electrons at the helium
      out.push(text("lab", 186, 14, vi ? "electron ở helium" : "electrons at the helium", "start"));
      [0, 1, 2].forEach(function (n) { out.push(line("grid", X(0), up(n), X(8), up(n)), text("num", X(0) - 8, up(n) + 4, String(n), "end")); });
      out.push(line("", X(0), up(END_N), X(8), up(END_N), ' stroke-width="1" stroke-dasharray="4 4" ' + ink("stroke", BOTH)));
      // the energy
      out.push(text("lab", 186, 146, vi ? "năng lượng" : "energy", "start"));
      [-2.8, -2, -1.4].forEach(function (e) { out.push(line("grid", X(0), low(e), X(8), low(e)), text("num", X(0) - 8, low(e) + 4, t.num(e, 1), "end")); });
      out.push(line("", X(0), low(END_E), X(8), low(END_E), ' stroke-width="1" stroke-dasharray="4 4" ' + ink("stroke", "#111827")));
      for (i = 0; i <= 8; i++) out.push(text("num", X(i), 254, String(i)));
      [[up, at, BOTH], [low, energy, "#111827"]].forEach(function (q) {
        var pts = w.map(function (p, k) { return [X(k), q[0](q[1](p))]; });
        for (i = 1; i < pts.length; i++) out.push(line("", pts[i - 1][0], pts[i - 1][1], pts[i][0], pts[i][1], ' stroke-width="2" ' + ink("stroke", q[2])));
        pts.forEach(function (p) { out.push('<circle r="4" ' + ink("fill", q[2]) + ' cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '"/>'); });
      });
      return out.join("");
    },
  };
})());
