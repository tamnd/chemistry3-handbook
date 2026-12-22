/* F1, chapter 6: one mole of gas goes from 10 L to 20 L and is at 25 °C at both ends. The reader sets the pressure under which it grows
   and walks along the way; see figure.yaml. The colours are those of figs/F1/_f1_06.py: violet when the pressure is held, red-brown
   when the volume is held. */
chbFigure("ways-and-work", (function () {
  var W = 400, H = 240, R = 0.08314462618, T = 298.15, P1 = R * T / 10, P2 = R * T / 20;
  var HP = "#5B3E8C", HV = "#B3471B", HT = "#0F6868", AREA = "#2F6E3F";
  var X0 = 44, X1 = 376, Y0 = 196, Y1 = 26;

  function X(v) { return X0 + (X1 - X0) * (v - 5) / 20; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 3; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function press(v) { return Math.max(P2, Math.min(P1, v.press >= 2.48 ? P1 : v.press <= 1.24 ? P2 : v.press)); }
  // The way has three parts: 25 % to the new pressure with the piston locked, 50 % to 20 L under this pressure, 25 % to the last one.
  function now(v) {
    var g = v.go / 100, q = press(v);
    if (g <= 0.25) return { p: P1 + (q - P1) * g / 0.25, v: 10, part: 0 };
    if (g <= 0.75) return { p: q, v: 10 + 10 * (g - 0.25) / 0.5, part: 1 };
    return { p: q + (P2 - q) * (g - 0.75) / 0.25, v: 20, part: 2 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = now(v);
      return { volume: s.v, kelvin: s.p * s.v / R, work: 100 * press(v) * (s.v - 10), say: v.go >= 100 ? "end" : s.part === 1 ? "moves" : "locked" };
    },
    draw: function (v, m, t) {
      var s = now(v), q = press(v), vi = t.lang === "vi", out = [], pts = [], i;
      function seg(a, b, d, e, attr) {
        return '<line x1="' + t.f2(X(a)) + '" y1="' + t.f2(Y(b)) + '" x2="' + t.f2(X(d)) + '" y2="' + t.f2(Y(e)) + '" ' + attr + "/>";
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + t.f2(X(10)) + '" y="' + t.f2(Y(q)) + '" width="' + t.f2(X(s.v) - X(10)) + '" height="' + t.f2(Y0 - Y(q)) + '" fill="' + AREA + '" fill-opacity="0.3"/>');
      [0, 1, 2, 3].forEach(function (y) {
        if (y) out.push(seg(5, y, 25, y, 'class="grid"'));
        out.push(text("num", X0 - 6, Y(y) + 3.5, y, "end"));
      });
      [5, 10, 15, 20, 25].forEach(function (x) {
        out.push(seg(x, 0, x, 3, 'class="grid"'));
        out.push(text("num", X(x), Y0 + 14, x));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X0 + 8, Y1 - 8, vi ? "áp suất (bar)" : "pressure (bar)", "start"));
      out.push(text("lab", X1 + 8, Y0 + 32, vi ? "thể tích (L)" : "volume (L)", "end"));
      for (i = 0; i <= 40; i++) pts.push(t.f2(X(10 + i / 4)) + "," + t.f2(Y(R * T / (10 + i / 4))));
      out.push('<polyline fill="none" stroke-width="1.2" stroke-dasharray="4 3" ' + ink("stroke", HT) + ' points="' + pts.join(" ") + '"/>');
      out.push(seg(10, P1, 10, s.part ? q : s.p, 'stroke-width="2.6" ' + ink("stroke", HV)));
      if (s.part) out.push(seg(10, q, s.v, q, 'stroke-width="2.6" ' + ink("stroke", HP)));
      if (s.part === 2) out.push(seg(20, q, 20, s.p, 'stroke-width="2.6" ' + ink("stroke", HV)));
      [[10, P1], [20, P2]].forEach(function (e) { out.push('<circle class="dot-b" r="3.4" cx="' + t.f2(X(e[0])) + '" cy="' + t.f2(Y(e[1])) + '"/>'); });
      out.push('<circle class="dot-a" r="5" cx="' + t.f2(X(s.v)) + '" cy="' + t.f2(Y(s.p)) + '"/>');
      if (m.work > 700) out.push(text("lab", (X(10) + X(s.v)) / 2, Y(0.5), Math.round(m.work) + " J"));
      return out.join("");
    }
  };
})());
