/* I3, chapter 8: the rate of a step with a waiting intermediate against the partner; see figure.yaml. */
chbFigure("two-limits-of-a-rate", (function () {
  var W = 460, H = 290, X0 = 48, X1 = 436, Y0 = 236, Y1 = 34, TOP = 12, LINE = "#1D4ED8", CEIL = "#BE123C", GRAY = "#64748B";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function x(c) { return X0 + (X1 - X0) * c / 2; }
  function y(k) { return Y0 - (Y0 - Y1) * k / TOP; }
  function rate(c, h) { return 10 * c / (h + c); }
  function line(a, b, c, d, extra) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" ' + extra + "/>"; }
  function text(a, b, s, anchor, cls) { return '<text class="' + (cls || "num") + '" x="' + a.toFixed(1) + '" y="' + b.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.partner / (v.half + v.partner);
      return { rate: 10 * s, share: 100 * s, say: v.partner <= v.half / 9.99 ? "little" : v.partner >= 9.99 * v.half ? "ceiling" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, c, d = "", end = Math.min(2, 1.15 * v.half);
      [0, 2, 4, 6, 8, 10].forEach(function (k) { out += text(X0 - 8, y(k) + 4, String(k), "end"); });
      [0, 0.5, 1, 1.5, 2].forEach(function (q) { out += text(x(q), Y0 + 18, vi ? String(q).replace(".", ",") : String(q)); });
      out += line(X0, Y0, X1, Y0, 'class="axis"') + line(X0, Y0, X0, Y1, 'class="axis"');
      out += line(X0, y(10), X1, y(10), 'stroke-width="1.6" stroke-dasharray="6 5" ' + ink("stroke", CEIL));
      out += line(X0, Y0, x(end), y(10 * end / v.half), 'stroke-width="1.6" stroke-dasharray="6 5" ' + ink("stroke", LINE));
      for (i = 0; i <= 200; i++) { c = 2 * i / 200; d += (i ? "L" : "M") + t.f2(x(c)) + " " + t.f2(y(rate(c, v.half))); }
      out += '<path d="' + d + '" fill="none" stroke-width="2.6" ' + ink("stroke", "#334155") + "/>";
      out += line(x(v.partner), Y0, x(v.partner), y(m.rate), 'stroke-width="1.2" ' + ink("stroke", GRAY));
      out += '<circle cx="' + t.f2(x(v.partner)) + '" cy="' + t.f2(y(m.rate)) + '" r="6.5" ' + ink("fill", CEIL) + "/>";
      out += text(X1, y(10) - 8, vi ? "m\u1ee9c tr\u1ea7n: b\u01b0\u1edbc \u0111\u1ea7u ch\u1eadm" : "ceiling: the first step is slow", "end");
      out += text(X0 - 30, 18, vi ? "h\u1eb1ng s\u1ed1 quan s\u00e1t, 0,0001 tr\u00ean gi\u00e2y" : "observed constant, 0.0001 per second", "start", "lab");
      return out + text((X0 + X1) / 2, H - 14, vi ? "n\u1ed3ng \u0111\u1ed9 c\u1ee7a L, mol/L" : "concentration of L, mol/L", "middle", "lab");
    },
  };
})());
