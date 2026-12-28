/* B2, chapter 10: a little oxygen comes to four loaded carriers; see figure.yaml. */
chbFigure("oxygen-pulse", (function () {
  var W = 460, H = 300, X0 = 48, X1 = 440, Y0 = 232, Y1 = 34, END = 20, STEP = 0.01, FILL = 1, BURN = 2;
  var INKS = ["#2563EB", "#7C3AED", "#C2570C", "#B91C1C"], NAMES = ["NAD", "Q", "cyt. c"], saved = {};
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, hex) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function X(s) { return X0 + s / END * (X1 - X0); }
  function Y(r) { return Y0 - r * (Y0 - Y1); }
  // Four loaded shares and the oxygen that is left. A hop needs a loaded giver and an empty taker.
  function speed(s) {
    var hop = [FILL * (1 - s[0]), s[0] * (1 - s[1]), s[1] * (1 - s[2]), s[2] * (1 - s[3]), BURN * s[3] * s[4] / (s[4] + 0.1)];
    return [hop[0] - hop[1], hop[1] - hop[2], hop[2] - hop[3], hop[3] - hop[4], -hop[4]];
  }
  function go(s, d, h) { return s.map(function (u, i) { return u + h * d[i]; }); }
  function run(gas) {
    if (saved[gas]) return saved[gas];
    var s = [1, 1, 1, 1, gas], out = [s], k, a, b, c, d;
    for (k = 0; k < Math.round(END / STEP); k++) {
      a = speed(s); b = speed(go(s, a, STEP / 2)); c = speed(go(s, b, STEP / 2)); d = speed(go(s, c, STEP));
      s = s.map(function (u, i) { return Math.max(0, u + STEP / 6 * (a[i] + 2 * b[i] + 2 * c[i] + d[i])); });
      out.push(s);
    }
    saved[gas] = out;
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = run(v.gas)[Math.round(v.time / STEP)];
      return { nad: 100 * s[0], q: 100 * s[1], cyt: 100 * s[2], haem: 100 * s[3], left: s[4],
        say: v.gas === 0 || v.time === 0 ? "still" : s[4] > 0.1 ? "runs" : s[3] < 0.95 || s[0] < 0.95 ? "fills" : "full" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", all = run(v.gas), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, d;
      if (v.gas > 0) {
        d = "M" + X(0).toFixed(1) + " " + Y(0).toFixed(1);
        for (k = 0; k < all.length; k += 10) d += "L" + X(k * STEP).toFixed(1) + " " + Y(all[k][4] / 8).toFixed(1);
        out += '<path d="' + d + "L" + X(END).toFixed(1) + " " + Y(0).toFixed(1) + 'Z" stroke="none" fill="#6B7280" fill-opacity="0.22"/>';
      }
      for (k = 0; k <= 4; k++) out += axis(X(5 * k), Y0, X(5 * k), Y0 + 4) + text(X(5 * k), Y0 + 18, 5 * k);
      for (k = 0; k <= 5; k++) out += axis(X0 - 4, Y(k / 5), X0, Y(k / 5)) + text(X0 - 8, Y(k / 5) + 4, 20 * k, "end");
      out += axis(X0, Y0, X1, Y0) + axis(X0, Y0, X0, Y1) + text(6, 16, vi ? "phần đã đầy, %" : "loaded share, %", "start") +
        text((X0 + X1) / 2, Y0 + 38, vi ? "thời gian, số bước nhảy trung bình" : "time, mean hops");
      INKS.forEach(function (hex, i) {
        d = "";
        for (k = 0; k < all.length; k += 10) d += (k ? "L" : "M") + X(k * STEP).toFixed(1) + " " + Y(all[k][i]).toFixed(1);
        out += '<path d="' + d + '" fill="none" stroke-width="2.4" ' + ink("stroke", hex) + "/>" +
          text(X0 + 4 + 98 * i + 10, H - 10, i < 3 ? NAMES[i] : vi ? "haem cuối cùng" : "last haem", "start", hex) +
          '<line x1="' + (X0 - 14 + 98 * i) + '" y1="' + (H - 14) + '" x2="' + (X0 + 8 + 98 * i) + '" y2="' + (H - 14) + '" stroke-width="3" ' + ink("stroke", hex) + "/>";
      });
      out += '<line x1="' + X(v.time).toFixed(1) + '" y1="' + Y0 + '" x2="' + X(v.time).toFixed(1) + '" y2="' + Y1 + '" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>";
      [m.nad, m.q, m.cyt, m.haem].forEach(function (r, i) { out += '<circle cx="' + X(v.time).toFixed(1) + '" cy="' + Y(r / 100).toFixed(1) + '" r="4.5" ' + ink("fill", INKS[i]) + "/>"; });
      return out;
    },
  };
})());
