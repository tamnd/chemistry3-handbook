/* M1, chapter 5: the shares of the chains and of the mass for one conversion. The still twin is figs/M1/m1-05-mass-share-three-conversions.py. */
chbFigure("flory-slider", (function () {
  var W = 440, H = 330, X0 = 50, UX = 0.75, FAR = 500, HIGH = 92;
  var BLUE = "#1D4ED8", TEAL = "#0F766E", BROWN = "#C2410C";
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function round(top) {                                      // the next of 1, 2, 5, 10 and so on
    var ten = Math.pow(10, Math.floor(Math.log(top) / Math.LN10)), k = [1, 2, 5, 10].filter(function (q) { return q * ten >= top * 0.999999; })[0];
    return k * ten;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.done / 100;
      return { number: 1 / (1 - p), mass: (1 + p) / (1 - p), wide: 1 + p, single: 100 * (1 - p) * (1 - p), say: v.done < 95 ? "short" : v.done < 99 ? "middle" : "long" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = v.done / 100, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function panel(y0, law, hex, name, mean, word) {
        var top = 0, pts = [], k, high, places, x = X0 + UX * mean;
        for (k = 1; k <= FAR; k++) top = Math.max(top, law(k));
        high = round(top);
        places = Math.max(0, 1 - Math.floor(Math.log(high / 2) / Math.LN10 + 1e-9));
        for (k = 1; k <= FAR; k++) pts.push(f1(X0 + UX * k) + "," + f1(y0 - HIGH * law(k) / high));
        out.push(text("lab", 6, y0 - HIGH - 20, name, "start"));
        [0, 0.5, 1].forEach(function (q) { out.push(text("num", X0 - 6, y0 - HIGH * q + 4, q ? t.num(high * q, places) : "0", "end")); });
        out.push('<line stroke-width="1.4" stroke-dasharray="5 3" x1="' + f1(x) + '" y1="' + y0 + '" x2="' + f1(x) + '" y2="' + (y0 - HIGH) + '" ' + ink("stroke", BROWN) + "/>");
        out.push('<polyline fill="none" stroke-width="2.2" points="' + pts.join(" ") + '" ' + ink("stroke", hex) + "/>");
        out.push('<line class="axis" x1="' + X0 + '" y1="' + y0 + '" x2="' + (X0 + UX * FAR) + '" y2="' + y0 + '"/>');
        out.push(text("lab", X0 + UX * FAR, y0 - HIGH - 20, word + " " + t.num(mean, 0), "end", BROWN));
        for (k = 0; k <= FAR; k += 100) out.push(text("num", X0 + UX * k, y0 + 14, t.num(k, 0)));
      }
      panel(130, function (x) { return 100 * Math.pow(p, x - 1) * (1 - p); }, BLUE, vi ? "tỉ lệ số mạch, %" : "share of the chains, percent", m.number, vi ? "trung bình theo số:" : "number average:");
      panel(284, function (x) { return 100 * x * Math.pow(p, x - 1) * (1 - p) * (1 - p); }, TEAL, vi ? "tỉ lệ khối lượng, %" : "share of the mass, percent", m.mass, vi ? "trung bình theo khối lượng:" : "mass average:");
      out.push(text("lab", X0 + UX * FAR / 2, 318, vi ? "độ dài, mắt" : "length, units"));
      return out.join("");
    },
  };
})());
