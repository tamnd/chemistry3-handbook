/* P8, chapter 5: a board of 100 seats seen from above. The law of Langmuir gives the number of molecules, and the slider "moment" shows
   the same board at another time: the number stays, the seats change; see figure.yaml. Still picture: figs/P8/p8-05-pictures.py (sliders). */
chbFigure("seats-with-sliders", (function () {
  var W = 420, H = 262, SEAT = "#15803D", R = 8.314462618, HOLD = 30000, T0 = 298.15;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function chance(k, m) { var s = Math.sin(12.9898 * (k + 1) + 78.233 * m) * 43758.5453; return s - Math.floor(s); }
  function taken(n, m) {
    var all = [], out = {}, k;
    for (k = 0; k < 100; k += 1) all.push([chance(k, m), k]);
    all.sort(function (a, b) { return a[0] - b[0]; });
    for (k = 0; k < n; k += 1) out[all[k][1]] = true;
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var K = Math.exp(HOLD / R * (1 / (273.15 + v.t) - 1 / T0)), p = Math.pow(10, v.lp), th = K * p / (1 + K * p);
      return { p: p, k: K, share: 100 * th, say: th < 0.1 ? "few" : th < 0.9 ? "middle" : "full" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = Math.round(m.share), now = taken(n, v.m), was = taken(n, v.m - 1), k, x, y, stayed = 0;
      out.push('<rect class="axis" fill="none" x="12" y="28" width="216" height="216"/>');
      for (k = 0; k < 100; k += 1) {
        x = 12 + 21.6 * (k % 10 + 0.5);
        y = 28 + 21.6 * (Math.floor(k / 10) + 0.5);
        if (now[k]) {
          out.push('<circle r="8.6" ' + ink("fill", SEAT) + ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/>');
          if (v.m > 1 && was[k]) { stayed += 1; out.push('<circle r="3" fill="#ffffff" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/>'); }
        } else out.push('<circle class="grid" r="8" fill="none" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/>');
      }
      out.push(text("lab", 12, 18, vi ? "bề mặt nhìn từ trên xuống" : "the surface, seen from above", "start"));
      out.push(text("num", 248, 60, (vi ? "chỗ có phân tử: " : "seats taken: ") + t.num(n, 0), "start"));
      out.push(text("num", 248, 80, (vi ? "chỗ trống: " : "seats empty: ") + t.num(100 - n, 0), "start"));
      if (v.m > 1) {
        out.push('<circle r="8.6" ' + ink("fill", SEAT) + ' cx="258" cy="124"/>', '<circle r="3" fill="#ffffff" cx="258" cy="124"/>');
        out.push(text("lab", 274, 128, vi ? "đã có phân tử" : "was taken before", "start"), text("lab", 274, 144, (vi ? "từ lúc trước: " : "too: ") + t.num(stayed, 0), "start"));
      }
      out.push(text("lab", 248, 200, vi ? "một nửa đầy ở" : "half full at", "start"), text("num", 248, 218, "p = 1/K = " + t.num(1 / m.k, 2) + " bar", "start"));
      return out.join("");
    },
  };
})());
