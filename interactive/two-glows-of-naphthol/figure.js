/* P9, chapter 8: the share of the base in the light that goes in and in the glow, against the pH; see figure.yaml. */
chbFigure("two-glows-of-naphthol", (function () {
  var W = 480, H = 320, X0 = 52, X1 = 462, Y0 = 262, Y1 = 36, DARK = 9.5, STAR = 2.8, GREEN = "#15803D", GREY = "#6B7280", INK = "#1F2328";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + '">' + s + "</text>"; }
  function acid(ph) { return 1 / (1 + Math.pow(10, ph - DARK)); }
  function glow(ph, k) { var a = acid(ph); return ((1 - a) * (1 + k) + a * k) / (1 + k + k * Math.pow(10, STAR - ph)); }
  function px(ph) { return X0 + (X1 - X0) * ph / 12; }
  function py(s) { return Y0 + (Y1 - Y0) * s; }
  function line(x0, y0, x1, y1, style) { return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + x1.toFixed(1) + '" y2="' + y1.toFixed(1) + '" style="' + style + '"/>'; }
  function curve(f, style) {
    var pts = [], i;
    for (i = 0; i <= 120; i += 1) pts.push(px(i / 10).toFixed(1) + "," + py(f(i / 10)).toFixed(1));
    return '<polyline points="' + pts.join(" ") + '" style="fill:none;' + style + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.pow(10, v.lose), e = 1e-9;
      var say = v.ph > DARK + e ? "ready" : v.ph < STAR - e ? "kept" : v.lose > 0.5 + e ? "quick" : v.lose < -0.5 - e ? "slow" : "race";
      return { dark: 100 * (1 - acid(v.ph)), glow: 100 * glow(v.ph, k), flat: 100 * k / (1 + k), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k = Math.pow(10, v.lose), x = px(v.ph), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += line(X0, Y0, X1, Y0, "stroke-width:1.2;" + ink("stroke", INK)) + line(X0, Y0, X0, Y1, "stroke-width:1.2;" + ink("stroke", INK));
      [0, 2, 4, 6, 8, 10, 12].forEach(function (q) { out += line(px(q), Y0, px(q), Y0 + 4, "stroke-width:1;" + ink("stroke", INK)) + word(px(q), Y0 + 19, String(q), "middle"); });
      [0, 0.5, 1].forEach(function (q) { out += line(X0 - 4, py(q), X0, py(q), "stroke-width:1;" + ink("stroke", INK)) + word(X0 - 8, py(q) + 5, t.num(q, q === 0.5 ? 1 : 0), "end"); });
      out += word((X0 + X1) / 2, Y0 + 40, "pH", "middle") + word(X0 - 40, 18, vi ? "ph\u1ea7n c\u1ee7a baz\u01a1" : "share of the base", "start");
      out += word(X1, 18, vi ? "ph\u00e1t s\u00e1ng" : "glow", "end", GREEN) + word(X1 - 90, 18, vi ? "h\u1ea5p th\u1ee5" : "takes light", "end", GREY);
      [STAR, DARK].forEach(function (q) { out += line(px(q), Y0, px(q), Y1, "stroke-width:1;stroke-dasharray:3 4;" + ink("stroke", GREY)); });
      out += curve(function (q) { return 1 - acid(q); }, "stroke-width:2;stroke-dasharray:7 5;" + ink("stroke", GREY));
      out += curve(function (q) { return glow(q, k); }, "stroke-width:3;" + ink("stroke", GREEN));
      out += line(x, Y0, x, Y1, "stroke-width:1.4;" + ink("stroke", INK));
      out += '<circle cx="' + x.toFixed(1) + '" cy="' + py(m.dark / 100).toFixed(1) + '" r="5" style="' + ink("fill", GREY) + '"/>';
      return out + '<circle cx="' + x.toFixed(1) + '" cy="' + py(m.glow / 100).toFixed(1) + '" r="6.5" style="' + ink("fill", GREEN) + '"/>';
    },
  };
})());
