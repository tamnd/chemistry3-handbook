/* B1, chapter 5: the melting curve of a protein with two states, from its heat of opening and its melting temperature. See figure.yaml. */
chbFigure("slide-the-stability", (function () {
  var W = 440, H = 290, X0 = 46, X1 = 428, TOP = 30, FOOT = 246, LOW = 290, HIGH = 380, R = 0.008314462618, BODY = 310;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 80%, var(--ink, #1a1a1a))"; }
  function X(k) { return X0 + (X1 - X0) * (k - LOW) / (HIGH - LOW); }
  function Y(s) { return FOOT - (FOOT - TOP) * s; }
  // the share of open chains at the temperature k, for the heat of opening h in kJ/mol and the melting temperature tm
  function open(k, h, tm) { return 1 / (1 + Math.exp(h / R * (1 / k - 1 / tm))); }
  // the temperature at which the share s is open
  function at(s, h, tm) { return 1 / (1 / tm - R / h * Math.log(s / (1 - s))); }
  function way(h, tm) {
    var out = [], k;
    for (k = 2 * LOW; k <= 2 * HIGH; k++) out.push(X(k / 2).toFixed(1) + "," + Y(open(k / 2, h, tm)).toFixed(1));
    return out.join(" ");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var body = 100 * open(BODY, v.heat, v.tm);
      return { body: body, width: at(0.9, v.heat, v.tm) - at(0.1, v.heat, v.tm), say: body > 1 ? "warm" : v.heat < 250 ? "flat" : v.heat > 450 ? "steep" : "middle" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, a = at(0.1, v.heat, v.tm), b = at(0.9, v.heat, v.tm), vi = t.lang === "vi", x;
      for (i = 0; i <= 4; i++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(i / 4) + '" y2="' + Y(i / 4) + '"/><text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + (Y(i / 4) + 4) + '">' + 25 * i + "</text>");
      for (i = LOW; i <= HIGH; i += 10) out.push('<text class="num" text-anchor="middle" x="' + t.f2(Math.min(X(i), W - 14)) + '" y="' + (FOOT + 16) + '">' + i + "</text>");
      out.push('<text class="lab" x="8" y="16">' + (vi ? "chuỗi đã mở, %" : "open chains, %") + '</text><text class="lab" text-anchor="end" x="' + X1 + '" y="' + (FOOT + 34) + '">' + (vi ? "nhiệt độ, K" : "temperature, K") + "</text>");
      // body temperature, the band from 10 to 90 percent, the curve of the start, and the curve
      out.push('<rect x="' + t.f2(X(a)) + '" y="' + TOP + '" width="' + t.f2(X(b) - X(a)) + '" height="' + (FOOT - TOP) + '" fill="#0F6868" fill-opacity="0.12"/>');
      out.push('<line class="ref" x1="' + t.f2(X(BODY)) + '" x2="' + t.f2(X(BODY)) + '" y1="' + FOOT + '" y2="' + TOP + '"/><text class="lab" text-anchor="middle" x="' + t.f2(X(BODY)) + '" y="' + (TOP - 5) + '">37 °C</text>');
      out.push('<polyline class="ref" points="' + way(400, 335) + '"/><polyline points="' + way(v.heat, v.tm) + '" style="fill:none;stroke-width:3;' + ink("stroke", "#0F6868") + '"/>');
      x = X(v.tm);
      out.push('<circle cx="' + t.f2(x) + '" cy="' + Y(0.5) + '" r="6" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;' + ink("fill", "#0F6868") + '"/>');
      out.push('<text class="lab" x="' + t.f2(x + 12) + '" y="' + (Y(0.5) + 18) + '">T<tspan dy="3" font-size="8">m</tspan><tspan dy="-3"> = ' + v.tm + " K</tspan></text>");
      return out.join("");
    }
  };
})());
