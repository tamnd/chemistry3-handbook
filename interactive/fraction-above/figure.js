/* P2, chapter 6: the part of the meetings beyond the activation energy. Left, the share of the meetings against their
   energy; the tail beyond Ea is drawn many times enlarged, and the power of ten stands beside it. Right, the part f on
   a log axis against 1000/T: a straight line for each Ea, and the dot is the chosen temperature. Computed from
   f = exp(-Ea/RT); see figure.yaml. */
chbFigure("fraction-above", (function () {
  var W = 400, H = 226, GAS = 8.31446261815324e-3, ZERO = 273.15;           // kJ/(mol K)
  var X0 = 20, X1 = 212, Y0 = 184, Y1 = 30, EMAX = 125, TOP = 0.45;
  var XA = 262, XB = 388, IA = 2.6, IB = 3.7, LOW = -20;

  function X(e) { return X0 + (X1 - X0) * e / EMAX; }
  function Y(s) { return Y0 - (Y0 - Y1) * s / TOP; }
  function U(x) { return XA + (XB - XA) * (x - IA) / (IB - IA); }
  function V(k) { return Y0 - (Y0 - Y1) * (k - LOW) / -LOW; }          // k is the power of ten
  function part(ea, temp) { return Math.exp(-ea / (GAS * (temp + ZERO))); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  function ten(k) { return '10<tspan dy="-4" font-size="8">' + (k < 0 ? "\u2212" : "") + Math.abs(k) + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = part(v.ea, v.temp);
      return { f: f, ten: part(v.ea, v.temp + 10) / f, temp: v.temp, ea: v.ea,
        say: v.ea === 50 && v.temp === 25 ? "start" : v.ea <= 30 ? "low" : v.ea >= 75 ? "high" : "middle" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", rt = GAS * (v.temp + ZERO), i, e;
      function share(x) { return Math.exp(-x / rt) / rt; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');

      // the share of the meetings, and its tail so much enlarged that one can see it
      var k = Math.floor(Math.log(0.3 / share(v.ea)) / Math.LN10), big = Math.pow(10, k), pts = [], tail = [];
      for (i = 0; i <= 200; i++) { e = EMAX * i / 200; pts.push(t.f2(X(e)) + "," + t.f2(Y(share(e)))); }
      for (i = 0; i <= 80; i++) {
        e = v.ea + 20 * i / 80;
        tail.push(t.f2(X(e)) + "," + t.f2(Y(big * share(e))));
      }
      out.push('<polygon class="fill-a" fill-opacity="0.25" points="' + tail.join(" ") + " " + t.f2(X(v.ea + 20)) + "," + Y0 + " " + t.f2(X(v.ea)) + "," + Y0 + '"/>');
      out.push('<polyline class="path" points="' + tail.join(" ") + '"/>', '<polyline fill="none" stroke="currentColor" stroke-width="1.4" points="' + pts.join(" ") + '"/>');
      out.push(line("axis", X0, Y0, X1 + 6, Y0), line("axis", X0, Y0, X0, Y1 - 8), line("ref", X(v.ea), Y0, X(v.ea), Y(0.36)));
      [0, 25, 50, 75, 100, 125].forEach(function (x) { out.push(line("tick", X(x), Y0, X(x), Y0 + 4), text("num", X(x), Y0 + 15, x)); });
      out.push(text("lab", X1 + 6, Y0 + 31, '<tspan class="it">E</tspan> (kJ/mol)', "end"), text("lab", X0 + 6, Y1 - 6, vi ? "phần của các va chạm" : "share of the meetings", "start"));
      out.push(text("lab", X(v.ea), Y(0.36) - 5, '<tspan class="it">E</tspan><tspan dy="3" font-size="8">a</tspan>'));
      out.push(text("lab", X(v.ea) + (v.ea > 70 ? -6 : 6), Y(0.32), (vi ? "phần đuôi × " : "tail × ") + (k === 1 ? "10" : ten(k)), v.ea > 70 ? "end" : "start"));

      // the straight line of log f, and faint the line of 50 kJ/mol
      function at(ea, x) { return -ea * x / (1000 * GAS) / Math.LN10; }
      out.push(line("axis", XA, Y0, XB + 4, Y0), line("axis", XA, Y0, XA, Y1 - 8));
      [0, -5, -10, -15, -20].forEach(function (p) { out.push(line("grid", XA, V(p), XB, V(p)), text("num", XA - 6, V(p) + 3.5, p ? ten(p) : "1", "end")); });
      [2.8, 3.2, 3.6].forEach(function (x) { out.push(line("tick", U(x), Y0, U(x), Y0 + 4), text("num", U(x), Y0 + 15, t.num(x, 1))); });
      out.push(line("ref", U(IA), V(at(50, IA)), U(IB), V(at(50, IB))), line("path", U(IA), V(at(v.ea, IA)), U(IB), V(at(v.ea, IB))));
      if (Math.abs(v.ea - 50) >= 20) out.push(text("num", XB + 6, V(at(50, 3.6)) - 8, "50 kJ/mol", "end"));
      var x = 1000 / (v.temp + ZERO);
      out.push('<circle class="dot-a" cx="' + t.f2(U(x)) + '" cy="' + t.f2(V(at(v.ea, x))) + '" r="4.5"/>');
      var y = V(at(v.ea, x)), below = y < Y1 + 22 || (v.ea > 50 && y < Y0 - 26), p10 = Math.floor(Math.log(m.f) / Math.LN10 + 1e-9);
      out.push(text("lab", U(x), y + (below ? 18 : -10), v.temp + " °C"));
      out.push(text("lab", XA + 6, Y1 - 6, '<tspan class="it">f</tspan> = ' + t.num(m.f / Math.pow(10, p10), 1) + " × " + ten(p10), "start"));
      out.push(text("lab", XB + 6, Y0 + 31, '1000/<tspan class="it">T</tspan> (1/K)', "end"));
      return out.join("");
    },
  };
})());
