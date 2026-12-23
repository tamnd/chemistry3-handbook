/* P3, chapter 13: ln K of the ammonia reaction against 1/T, with the heat of each temperature and with that of 25 °C; see
   figure.yaml. */
chbFigure("line-of-ln-k", (function () {
  var W = 420, H = 250, X0 = 46, X1 = 396, Y0 = 208, Y1 = 26, SLOPE = 11.0413, CURVE = "#0F6868", LINE = "#B45309";
  // ln K at 25, 50, 75, ... 600 °C, from the JANAF tables (1998)
  var LNK = [
    13.203, 10.3222, 7.8265, 5.6404, 3.7078, 1.9861, 0.4417, -0.9525, -2.2181, -3.3727, -4.4303, -5.403,
    -6.3007, -7.1322, -7.9049, -8.6245, -9.296, -9.9238, -10.5122, -11.0651, -11.5861, -12.0779, -12.5428, -12.9828,
  ];
  function u(t) { return 1000 / (t + 273.15); }
  function line(t) { return LNK[0] + SLOPE * (u(t) - u(25)); }
  function X(t) { return X0 + (X1 - X0) * (u(t) - 1.1) / 2.4; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v + 14) / 29; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function seg(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = LNK[Math.round(v.t / 25) - 1], b = line(v.t), f = Math.exp(b - a);
      return { a: a, b: b, f: f, say: v.t < 26 ? "start" : f < 1.1 ? "near" : f < 2 ? "apart" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p = [], q = [], i, s;
      [-10, -5, 0, 5, 10, 15].forEach(function (y) { out.push(seg(y ? "grid" : "axis", X0, Y(y), X1, Y(y)), text("num", X0 - 6, Y(y) + 4, t.num(y, 0), "end")); });
      out.push(seg("axis", X0, Y0, X1, Y0), seg("axis", X0, Y0, X0, Y1 - 4));
      [450, 300, 200, 100, 25].forEach(function (s) { out.push(seg("tick", X(s), Y0, X(s), Y0 + 4), text("num", X(s), Y0 + 16, s + " °C")); });
      out.push(text("lab", X0 + 2, 14, "ln K", "start"), text("lab", X1, Y0 + 34, vi ? "1/T, lạnh ở bên phải" : "1/T, cold on the right", "end"));
      for (i = 0; i < LNK.length; i++) { s = 25 + 25 * i; p.push(t.f2(X(s)) + "," + t.f2(Y(LNK[i]))); q.push(t.f2(X(s)) + "," + t.f2(Y(line(s)))); }
      out.push('<polyline fill="none" stroke-width="1.6" stroke-dasharray="6 4" ' + ink("stroke", LINE) + ' points="' + q.join(" ") + '"/>');
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", CURVE) + ' points="' + p.join(" ") + '"/>');
      out.push(seg("ref", X(v.t), Y0, X(v.t), Y(m.b)));
      out.push('<circle r="5" ' + ink("fill", LINE) + ' cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(m.b)) + '"/>', '<circle r="5" ' + ink("fill", CURVE) + ' cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(m.a)) + '"/>');
      out.push(text("lab", X(200) - 14, Y(line(200)) - 14, vi ? "nhiệt ở 25 °C" : "heat of 25 °C", "end"), text("lab", X(250) + 22, Y(LNK[9]) + 8, vi ? "nhiệt ở từng nhiệt độ" : "heat of each temperature", "start"));
      return out.join("");
    },
  };
})());
