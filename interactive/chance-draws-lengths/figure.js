/* M1, chapter 5: chains from random draws and the share of each length beside the law. The still twin is figs/M1/m1-05-sample-of-forty-chains.py. */
chbFigure("chance-draws-lengths", (function () {
  var W = 440, H = 330, P = 0.9, X0 = 40, X1 = 430, YA = 118, YB = 284, TALL = 78, HIGH = 104, LONG = 40, TOP = 20, ALL = [];
  var BLUE = "#1D4ED8", TEAL = "#0F766E", BROWN = "#C2410C";
  (function () {                                             // 2000 chains from a fixed start
    var now = 39, n;
    while (ALL.length < 2000) {
      n = 0;
      do {
        now = (now * 16807) % 2147483647;
        n++;
      } while (now < P * 2147483647);
      ALL.push(n);
    }
  })();
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function bar(x, y, wide, tall, hex) {
    return '<rect x="' + f1(x) + '" y="' + f1(y - tall) + '" width="' + f1(wide) + '" height="' + f1(tall) + '" ' + ink("fill", hex) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var some = ALL.slice(0, v.chains), sum = 0, squares = 0;
      some.forEach(function (n) { sum += n; squares += n * n; });
      return { mean: sum / v.chains, mass: squares / sum, longest: Math.max.apply(null, some), say: v.chains < 100 ? "few" : v.chains < 1000 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], some = ALL.slice(0, v.chains), last = some.slice(-40), step = (X1 - X0) / 40;
      var counts = [], pts = [], k, y;
      out.push(text("lab", 6, 16, vi ? "độ dài của các mạch rút sau cùng, mắt" : "length of the last chains drawn, units", "start"));
      [0, 20, 40].forEach(function (x) { out.push(text("num", X0 - 6, YA - TALL * x / 40 + 4, t.num(x, 0), "end")); });
      last.forEach(function (n, i) { out.push(bar(X0 + i * step + 1.5, YA, step - 3, TALL * Math.min(n, 42) / 40, BLUE)); });
      y = f1(YA - TALL / 4);
      out.push('<line stroke-width="1.4" stroke-dasharray="5 3" x1="' + X0 + '" y1="' + y + '" x2="' + X1 + '" y2="' + y + '" ' + ink("stroke", BROWN) + "/>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + YA + '" x2="' + X1 + '" y2="' + YA + '"/>');
      out.push(text("lab", 6, 150, vi ? "tỉ lệ số mạch, %; đường cong: định luật" : "share of the chains, percent; curve: the law", "start"));
      for (k = 0; k <= LONG; k++) counts.push(0);
      some.forEach(function (n) { if (n <= LONG) counts[n]++; });
      [0, 10, 20].forEach(function (x) { out.push(text("num", X0 - 6, YB - HIGH * x / TOP + 4, t.num(x, 0), "end")); });
      for (k = 1; k <= LONG; k++) {
        out.push(bar(X0 + (k - 1) * step + 1.5, YB, step - 3, HIGH * Math.min(TOP + 1, 100 * counts[k] / v.chains) / TOP, TEAL));
        pts.push(f1(X0 + (k - 0.5) * step) + "," + f1(YB - HIGH * 100 * Math.pow(P, k - 1) * (1 - P) / TOP));
        if (k === 1 || k % 10 === 0) out.push(text("num", X0 + (k - 0.5) * step, YB + 14, t.num(k, 0)));
      }
      out.push('<polyline fill="none" stroke-width="2" points="' + pts.join(" ") + '" ' + ink("stroke", BROWN) + "/>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + YB + '" x2="' + X1 + '" y2="' + YB + '"/>');
      out.push(text("lab", (X0 + X1) / 2, YB + 32, vi ? "độ dài, mắt" : "length, units"));
      return out.join("");
    },
  };
})());
