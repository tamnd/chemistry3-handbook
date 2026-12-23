/* P4, chapter 12: one over k against the viscosity, 1/k = 1/k_act + 3 eta/(8RT) at 25 °C. See figure.yaml. */
chbFigure("viscosity-test", (function () {

  var W = 460, H = 250, RT = 8.314462618 * 298.15, SLOPE = 3 / (8 * RT) * 1e-6 * 1e10;      // in 10^-10 mol s/L for each mPa s
  var L = 58, B = 206, X1 = 420, Y0 = 28;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var act = Math.pow(10, 10 - v.act), way = SLOPE * v.eta, share = 100 * way / (act + way);
      return { k: 10 / (act + way), share: share, say: share < 20 ? "act" : share > 80 ? "way" : "both" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", act = Math.pow(10, 10 - v.act), end = act + 5 * SLOPE, top = end > 60 ? 120 : end > 24 ? 60 : end > 12 ? 24 : 12, i;
      function X(e) { return L + (X1 - L) * e / 5; }
      function Y(r) { return B - (B - Y0) * r / top; }
      function area(hex, pts) { return '<polygon fill-opacity="0.22" ' + ink("fill", hex) + ' points="' + pts.map(function (p) { return t.f2(X(p[0])) + "," + t.f2(Y(p[1])); }).join(" ") + '"/>'; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= 4; i++) { if (i) out.push(line("grid", L, Y(top * i / 4), X1, Y(top * i / 4))); out.push(text("num", L - 6, Y(top * i / 4) + 3.5, t.num(top * i / 4, 0), "end")); }
      for (i = 0; i <= 5; i++) out.push(text("num", X(i), B + 15, t.num(i, 0)));
      out.push(area("#86198F", [[0, 0], [5, 0], [5, act], [0, act]]), area("#0F6868", [[0, act], [5, act], [5, end]]));
      out.push(line("axis", L, B, X1 + 8, B), line("axis", L, B, L, Y0 - 8));
      out.push('<line stroke-width="2.4" ' + ink("stroke", "#374151") + ' x1="' + X(0) + '" y1="' + t.f2(Y(act)) + '" x2="' + X(5) + '" y2="' + t.f2(Y(end)) + '"/>');
      out.push('<line stroke-width="6" ' + ink("stroke", "#86198F") + ' x1="' + t.f2(X(v.eta)) + '" x2="' + t.f2(X(v.eta)) + '" y1="' + B + '" y2="' + t.f2(Y(act)) + '"/>');
      out.push('<line stroke-width="6" ' + ink("stroke", "#0F6868") + ' x1="' + t.f2(X(v.eta)) + '" x2="' + t.f2(X(v.eta)) + '" y1="' + t.f2(Y(act)) + '" y2="' + t.f2(Y(act + SLOPE * v.eta)) + '"/>');
      out.push(text("lab", L + 6, Y0 - 10, (vi ? "1/k theo 10" : "1/k in 10") + '<tspan dy="-5" font-size="80%">−10</tspan><tspan dy="5">&#160;L</tspan><tspan dy="-5" font-size="80%">−1</tspan><tspan dy="5">&#160;mol s</tspan>', "start"), text("lab", X1 + 8, B + 32, vi ? "độ nhớt, mPa s" : "viscosity, mPa s", "end"));
      out.push(text("lab", L + 4, B + 32, vi ? "tím: phản ứng" : "violet: the act", "start", ' style="fill:#86198F"'), text("lab", L + 120, B + 32, vi ? "xanh: quãng đường" : "teal: the way", "start", ' style="fill:#0F6868"'));
      return out.join("");
    },
  };
})());
