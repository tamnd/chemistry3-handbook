/* F1, chapter 11: a row of coin throws, the number of heads minus half, and the share of heads; see figure.yaml. A small fixed random
   rule (Park and Miller) throws the coins. The colours are those of the chapter (figs/F1/_f1_11.py), mixed with the page. */
chbFigure("share-of-heads", (function () {
  var W = 400, H = 214, STAGES = [0, 100, 1000, 10000], NUMBER = "#B3471B", SHARE = "#4C7391", BAND = "#0F6868";
  var TOP = 34, FOOT = 170, LEFT = [36, 236], WIDE = 148, kept = {};
  function run(r) {
    if (kept[r]) return kept[r];
    var x = 7919 * r + 13, i, s = [0];
    for (i = 0; i < 20; i++) x = x * 16807 % 2147483647;
    for (i = 1; i <= 10000; i++) { x = x * 16807 % 2147483647; s.push(s[i - 1] + (2 * x < 2147483647 ? 0.5 : -0.5)); }
    return (kept[r] = s);
  }
  function css(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--paper, #ffffff))"'; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = STAGES[v.stage], off = run(v.run)[n];
      return { heads: n / 2 + off, apart: off, share: 100 * (0.5 + off / n), say: ["", "few", "some", "many"][v.stage] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = STAGES[v.stage], s = run(v.run), out = [], high = [15, 50, 150][v.stage - 1], i, k, p;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 1].forEach(function (panel) {
        var x0 = LEFT[panel], mid = (TOP + FOOT) / 2, half = (FOOT - TOP) / 2, up = [], down = [], line = [];
        function X(k) { return x0 + WIDE * k / n; }
        function Y(q) { return mid - half * Math.max(-1, Math.min(1, q)); }
        for (i = 0; i <= 200; i++) {
          k = i * n / 200;
          if (panel && k === 0) continue;
          p = panel ? 1 / (2 * Math.sqrt(k)) / 0.15 : Math.sqrt(k) / 2 / high;
          up.push(t.f2(X(k)) + "," + t.f2(Y(p))); down.unshift(t.f2(X(k)) + "," + t.f2(Y(-p)));
          p = Math.round(k);
          if (panel && p < n / 100) continue;
          line.push(t.f2(X(p)) + "," + t.f2(Y(panel ? s[p] / p / 0.15 : s[p] / high)));
        }
        out.push('<polygon points="' + up.concat(down).join(" ") + '" ' + css("fill", BAND, 18) + "/>");
        out.push('<line class="ref" x1="' + x0 + '" x2="' + (x0 + WIDE) + '" y1="' + mid + '" y2="' + mid + '"/>');
        out.push('<line class="axis" x1="' + x0 + '" y1="' + FOOT + '" x2="' + x0 + '" y2="' + (TOP - 6) + '"/>');
        out.push('<line class="axis" x1="' + x0 + '" y1="' + FOOT + '" x2="' + (x0 + WIDE + 6) + '" y2="' + FOOT + '"/>');
        [-1, 0, 1].forEach(function (q) {
          out.push(text("num", x0 - 5, Y(q) + 3.5, panel ? t.num(0.5 + 0.15 * q, 2) : (q * high), "end"));
        });
        out.push(text("num", X(n / 2), FOOT + 15, n / 2)); out.push(text("num", X(n), FOOT + 15, n));
        out.push(text("num", X(n), FOOT + 30, vi ? "lần tung" : "throws", "end"));
        out.push(text("lab", x0 + 5, TOP - 14, panel ? (vi ? "phần mặt ngửa" : "share of heads") : (vi ? "mặt ngửa trừ một nửa" : "heads minus half"), "start"));
        out.push('<polyline fill="none" stroke-width="1.5" ' + ink("stroke", panel ? SHARE : NUMBER) + ' points="' + line.join(" ") + '"/>');
      });
      return out.join("");
    }
  };
})());
