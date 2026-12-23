/* A1, chapter 4: a hundred molecules of an acid at a pH, and the shares of its forms. Each molecule has a fixed number
   between 0 and 1 and gives its next proton when the share of the forms that have lost at least so many passes it. So a dot
   changes in one direction while the pH moves. The still picture is figs/A1/a1-04-ph-slider-crowd.py. */
chbFigure("ph-slider-crowd", (function () {
  var W = 420, H = 262, X0 = 240, X1 = 408, Y0 = 222, Y1 = 26;
  var FILL = ["#E6EEFD", "#A9C4F8", "#3F74E3", "#12307A"], INK = ["#12307A", "#12307A", "#FFFFFF", "#FFFFFF"], LINE = ["#7A9FEF", "#3F74E3", "#1D4ED8", "#12307A"];
  var ACIDS = [[3.128, 4.761, 6.396], [2.148, 7.199, 12.35], [3.036, 4.366], [6.35, 10.33], [4.757]];
  var RANK, k;
  for (k = 0, RANK = [1]; k < 99; k++) RANK.push(2 * RANK[k] % 101);   // the powers of 2 modulo 101 are 1 to 100, each once

  function shares(pk, ph) {
    var a = [1], sum = 1;
    pk.forEach(function (p) { a.push(a[a.length - 1] * Math.pow(10, ph - p)); sum += a[a.length - 1]; });
    return a.map(function (x) { return x / sum; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = shares(ACIDS[v.acid - 1], v.ph), z = 0, best = 0;
      a.forEach(function (x, i) { z += i * x; if (x > a[best]) best = i; });
      return { z: z, best: best, top: 100 * a[best], say: a[best] > 0.9 ? "alone" : a[best] > 0.55 ? "mostly" : "mixed" };
    },
    draw: function (v, m, t) {
      var pk = ACIDS[v.acid - 1], a = shares(pk, v.ph), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, j, n, u, x, y, d;
      function X(p) { return X0 + (X1 - X0) * p / 14; }
      function Y(s) { return Y0 - (Y0 - Y1) * s; }
      function lost(k) { return a.slice(k).reduce(function (s, b) { return s + b; }, 0); }
      for (i = 0; i < 100; i++) {
        u = (RANK[i] - 0.5) / 100;
        for (n = 0; n < pk.length && lost(n + 1) > u; n++);
        x = 17 + 20.5 * (i % 10); y = 33 + 20.5 * Math.floor(i / 10);
        out.push('<circle cx="' + x + '" cy="' + y + '" r="8.6" fill="' + FILL[n] + '" stroke="#12307A" stroke-width="0.8"/><text x="' + x + '" y="' + (y + 3.8) +
          '" font-size="10.5" text-anchor="middle" fill="' + INK[n] + '">' + n + "</text>");
      }
      for (j = 0; j <= 14; j += 2) out.push('<line class="grid" x1="' + t.f2(X(j)) + '" x2="' + t.f2(X(j)) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + t.f2(X(j)) + '" y="' + (Y0 + 15) + '" text-anchor="middle">' + j + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push('<text class="num" x="' + X0 + '" y="17" text-anchor="middle">100 %</text><text class="lab" x="' + X1 + '" y="' + (Y0 + 33) + '" text-anchor="end">pH</text>');
      for (n = 0; n <= pk.length; n++) {
        for (d = "", j = 0; j <= 140; j++) d += (j ? "L" : "M") + t.f2(X(j / 10)) + " " + t.f2(Y(shares(pk, j / 10)[n]));
        out.push('<path fill="none" stroke="' + LINE[n] + '" stroke-width="2" d="' + d + '"/>');
      }
      out.push('<line class="ref" x1="' + t.f2(X(v.ph)) + '" x2="' + t.f2(X(v.ph)) + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      for (n = 0; n <= pk.length; n++) out.push('<circle cx="' + t.f2(X(v.ph)) + '" cy="' + t.f2(Y(a[n])) + '" r="4" fill="' + LINE[n] + '"/>');
      return out.join("");
    },
  };
})());
