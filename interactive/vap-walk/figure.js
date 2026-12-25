/* T1, chapter 6: air on the chart of moist air is brought to another temperature; see figure.yaml. */
chbFigure("vap-walk", (function () {
  var W = 460, H = 300, BLUE = "#1F6FB8", RED = "#B91C1C", X0 = 44, X1 = 384, Y0 = 256, Y1 = 26, P = 101.325, RATIO = 0.62193497;
  /* The vapour pressure of water in kPa, by equation 30 of IAPWS-IF97. */
  function star(celsius) {
    var t = celsius + 273.15, v = t - 0.23855557567849 / (t - 650.17534844798);
    var a = v * v + 1167.0521452767 * v - 724213.16703206, b = -17.073846940092 * v * v + 12020.82470247 * v - 3232555.0322333, c = 14.91510861353 * v * v - 4823.2657361591 * v + 405113.40542057;
    return 1000 * Math.pow(2 * c / (-b + Math.sqrt(b * b - 4 * a * c)), 4);
  }
  function grams(p) { return 1000 * RATIO * p / (P - p); }
  function at(t, w) { return (X0 + (X1 - X0) * t / 40).toFixed(1) + " " + (Y0 - (Y0 - Y1) * w / 50).toFixed(1); }
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
  function line(share, from, to) {
    var d = "";
    for (var k = 0; k <= 40; k++) { var t = from + (to - from) * k / 40; d += (k ? "L" : "M") + at(t, grams(share * star(t))); }
    return d;
  }
  function dot(t, w, fill) { var p = at(t, w).split(" "); return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="5.5" fill="' + fill + '" stroke="' + RED + '" stroke-width="1.6"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var before = grams(v.f / 100 * star(v.t)), full = grams(star(v.e)), after = Math.min(before, full), gone = before - after;
      var p = P * after / (1000 * RATIO + after);
      return { before: before, gone: gone, percent: 100 * p / star(v.e), say: v.e > v.t ? "warm" : v.e === v.t ? "stay" : gone > 1e-9 ? "drip" : "cool" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = 0; k <= 50; k += 10) out += '<path class="axis" d="M' + at(0, k) + "L" + at(40, k) + '" style="stroke-opacity:' + (k ? 0.18 : 1) + '"/>' + text(X0 - 6, (Y0 - (Y0 - Y1) * k / 50 + 4).toFixed(1), k, "end");
      for (k = 0; k <= 40; k += 10) out += '<path class="axis" d="M' + at(k, 0) + "L" + at(k, 50) + '" style="stroke-opacity:' + (k ? 0.18 : 1) + '"/>' + text((X0 + (X1 - X0) * k / 40).toFixed(1), Y0 + 16, k);
      out += text(X0 - 30, 14, vi ? "nước, g cho 1 kg không khí khô" : "water, g for 1 kg of dry air", "start") + text((X0 + X1) / 2, Y0 + 34, vi ? "nhiệt độ, °C" : "temperature, °C");
      [20, 40, 60, 80, 100].forEach(function (f) {
        out += '<path d="' + line(f / 100, 0, 40) + '" fill="none" stroke="' + (f === 100 ? BLUE : "#6B7280") + '" stroke-width="' + (f === 100 ? 2.2 : 1) + '"/>' + text(X1 + 9, (Y0 - (Y0 - Y1) * grams(f / 100 * star(40)) / 50 + 4).toFixed(1), f + " %", "start", f === 100 ? BLUE : "");
      });
      var after = m.before - m.gone, d = "M" + at(v.t, m.before);
      if (m.gone > 1e-9) {
        var lo = v.e, hi = v.t;
        for (k = 0; k < 40; k++) { var mid = (lo + hi) / 2; if (grams(star(mid)) < m.before) lo = mid; else hi = mid; }
        d += "L" + at(lo, m.before) + line(1, lo, v.e).replace("M", "L");
        var x = X0 + (X1 - X0) * v.e / 40, y1 = Y0 - (Y0 - Y1) * m.before / 50, y2 = Y0 - (Y0 - Y1) * after / 50;
        out += '<path d="M' + x.toFixed(1) + " " + y1.toFixed(1) + "V" + y2.toFixed(1) + '" stroke="' + BLUE + '" stroke-width="5" stroke-opacity="0.45"/>';
      } else d += "L" + at(v.e, m.before);
      out += '<path d="' + d + '" fill="none" stroke="' + RED + '" stroke-width="2.6"/>' + dot(v.t, m.before, RED) + dot(v.e, after, "#FFFFFF");
      return out + text(X0 + 4, 44, (vi ? "rời đi: " : "leaves: ") + t.num(m.gone, 1) + " g", "start", BLUE);
    },
  };
})());
