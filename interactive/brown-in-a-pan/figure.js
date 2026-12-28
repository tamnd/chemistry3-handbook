/* E3, chapter 5: brown against time for a wet surface in a pan. The broken curve keeps the first setting; the strip below shows the colour. See figure.yaml. */
chbFigure("brown-in-a-pan", (function () {
  var W = 460, H = 290, X0 = 44, X1 = 436, Y0 = 196, Y1 = 30, LONG = 30, MOST = 6, RED = "#B91C1C", GREY = "#6B7280", BLUE = "#0369A1", INK = "#1F2328";
  var CRUST = [[251, 246, 234], [243, 226, 190], [228, 191, 130], [203, 147, 80], [165, 104, 46], [122, 69, 25], [78, 42, 16]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function rate(v, temp) { return Math.pow(2, v.ph - 6) / 3 * Math.exp(-110000 / 8.314 * (1 / (temp + 273.15) - 1 / 423.15)); }   // per minute
  function dry(v) { return (60 * Math.log((v.pan - 20) / (v.pan - 100)) + v.water * 2257 / (200 * 0.01 * (v.pan - 100))) / 60; }
  function sums(v) {                                                                                                // k t for each second after the water
    var all = [0], a = rate(v, 100), b, i;
    for (i = 1; i <= 600; i += 1) {
      b = rate(v, v.pan - (v.pan - 100) * Math.exp(-i / 60));
      all.push(all[i - 1] + (a + b) / 120);
      a = b;
    }
    return all;
  }
  function tau(v, all, min) {                                                                                       // minutes after the water
    var s = min * 60, i = Math.floor(s);
    if (s <= 0) return 0;
    return i >= 600 ? all[600] + (min - 10) * rate(v, v.pan) : all[i] + (s - i) * (all[i + 1] - all[i]);
  }
  function brown(x) { return x - 1 + Math.exp(-x); }
  function px(min) { return X0 + (X1 - X0) * min / LONG; }
  function py(step) { return Y0 - (Y0 - Y1) * step / MOST; }
  function curve(v, t) {
    var all = sums(v), wait = dry(v), d = "M" + t.f2(px(0)) + " " + t.f2(py(0)) + "L" + t.f2(px(Math.min(wait, LONG))) + " " + t.f2(py(0)), k, b;
    for (k = wait; k <= LONG; k += 0.05) {                                                                          // ends where it leaves the picture
      b = brown(tau(v, all, k - wait));
      d += "L" + t.f2(px(k)) + " " + t.f2(py(Math.min(b, MOST)));
      if (b >= MOST) break;
    }
    return d;
  }
  function crust(b) {
    var x = Math.min(Math.max(b, 0), MOST), k = Math.min(Math.floor(x), MOST - 1), c = [0, 1, 2].map(function (i) { return Math.round(CRUST[k][i] + (x - k) * (CRUST[k + 1][i] - CRUST[k][i])); });
    return "rgb(" + c.join(",") + ")";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var want = 3.5, all = sums(v), wait = dry(v), i, more;
      for (i = 0; i < 60; i += 1) want = 4 - Math.exp(-want);
      if (all[600] < want) more = 10 + (want - all[600]) / rate(v, v.pan);
      else {
        for (i = 0; all[i + 1] < want; i += 1);
        more = (i + (want - all[i]) / (all[i + 1] - all[i])) / 60;
      }
      return { dry: wait, three: wait + more, say: wait > more ? "water" : "brown" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, all = sums(v), x = px(m.dry), step = (X1 - X0) / 60;
      for (k = 0; k <= MOST; k += 1) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 6, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= LONG; k += 5) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 18, t.num(k, 0));
      out += '<path fill="none" stroke-width="1.5" stroke-dasharray="5 4" ' + ink("stroke", GREY) + ' d="' + curve({ pan: 150, water: 3, ph: 6 }, t) + '"/>';
      out += line("", x, Y0, x, Y1 + 8, ' stroke-width="1.2" stroke-dasharray="2 3" ' + ink("stroke", BLUE));
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", RED) + ' d="' + curve(v, t) + '"/>';
      if (m.three <= LONG) out += '<circle r="4.5" ' + ink("fill", RED) + ' cx="' + t.f2(px(m.three)) + '" cy="' + t.f2(py(3)) + '"/>';
      for (k = 0; k < 60; k += 1) {                                                                                 // the colour of the surface, one field for half a minute
        out += '<rect x="' + t.f2(X0 + k * step) + '" y="244" width="' + t.f2(step + 0.3) + '" height="22" fill="' + crust(brown(tau(v, all, (k + 0.5) / 2 - m.dry))) + '"/>';
      }
      out += '<rect x="' + X0 + '" y="244" width="' + (X1 - X0) + '" height="22" fill="none" stroke-width="1" ' + ink("stroke", INK) + "/>";
      out += text("num", 8, 16, vi ? "độ nâu, bậc của thang xám" : "brown, steps of the grey scale", "start");
      out += text("num", (X0 + X1) / 2, 234, vi ? "thời gian, phút" : "time, minutes");
      return out + text("num", (X0 + X1) / 2, 282, vi ? "màu của bề mặt (vẽ theo ý tưởng)" : "colour of the surface (drawn as an idea)");
    },
  };
})());
