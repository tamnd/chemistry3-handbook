/* P3, chapter 6: the energy of one mole of argon in a rigid flask against its entropy, with the tangent at a temperature of your choice. Its foot on the axis is A.
   See figure.yaml. */
chbFigure("tangent-legendre", (function () {
  var W = 400, H = 225, X0 = 60, X1 = 370, C = 1.5 * 8.314462618, HEAT = "#BE123C", FREE = "#0F766E", INK = "#5A6470";
  var WORDS = { en: ["entropy, J/K", "energy, kJ"], vi: ["entropy, J/K", "n\u0103ng l\u01b0\u1ee3ng, kJ"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = C * v.t, s = C * Math.log(v.t / 100), a = u - v.t * s;
      return { u: u, s: s, a: a, say: a > 0 ? "above" : v.t < 400 ? "below" : "deep" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "", end;
      function x(s) { return X0 + (X1 - X0) * s / 23; }
      function y(j) { return 142 - j * 0.0172; }
      function text(px, py, a, how, col) { o.push('<text class="lab" x="' + px + '" y="' + py + '" text-anchor="' + (how || "middle") + '"' + (col ? ' style="' + ink("fill", col) + '"' : "") + ">" + a + "</text>"); }
      o.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + y(0) + '" y2="' + y(0) + '" stroke-width="1.2" style="' + ink("stroke", INK) + '"/>');
      o.push('<line x1="' + X0 + '" x2="' + X0 + '" y1="' + y(6900) + '" y2="' + y(-4300) + '" stroke-width="1.2" style="' + ink("stroke", INK) + '"/>');
      for (k = -4; k <= 6; k += 2) text(X0 - 8, y(1000 * k) + 4, t.num(k, 0), "end");
      for (k = 5; k <= 20; k += 5) text(x(k), y(0) + 15, k);
      for (k = 0; k <= 80; k++) d += (k ? "L" : "M") + x(20.4 * k / 80).toFixed(1) + " " + y(100 * C * Math.exp(20.4 * k / 80 / C)).toFixed(1);
      o.push('<path d="' + d + '" fill="none" stroke-width="2.4" style="' + ink("stroke", INK) + '"/>');
      end = Math.min(22.5, (6900 - m.a) / v.t);
      o.push('<line x1="' + X0 + '" y1="' + y(m.a).toFixed(1) + '" x2="' + x(end).toFixed(1) + '" y2="' + y(m.a + v.t * end).toFixed(1) + '" stroke-width="2" style="' + ink("stroke", HEAT) + '"/>');
      o.push('<circle cx="' + x(m.s).toFixed(1) + '" cy="' + y(m.u).toFixed(1) + '" r="5.5" stroke-width="2" style="' + ink("fill", HEAT, 35) + ";" + ink("stroke", HEAT) + '"/>');
      o.push('<circle cx="' + X0 + '" cy="' + y(m.a).toFixed(1) + '" r="5.5" stroke-width="2" style="' + ink("fill", FREE, 35) + ";" + ink("stroke", FREE) + '"/>');
      text(X0 + 11, y(m.a) + 14, "A", "start", FREE); text(x(m.s) + (m.s < 4 ? 4 : -9), y(m.u) - 9, t.num(v.t, 0) + " K", m.s < 4 ? "start" : "end", HEAT);
      text(X1, y(0) + 32, w[0], "end"); text(8, 15, w[1], "start");
      return o.join("");
    },
  };
})());
