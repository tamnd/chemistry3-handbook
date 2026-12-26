/* O2, chapter 12: the chains of a haloalkane in the four products with ammonia, a model with equal steps. See figure.yaml. */
chbFigure("stepwise-shares", (function () {

  var W = 460, H = 280, X = 52, Y = 218, HIGH = 180, INK = ["#86198F", "#B45309", "#BE123C", "#0F6868"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function rain(t) {                                                        // nitrogen atoms with 0 to 4 chains for t drops on average
    var p = [Math.exp(-t)], k;
    for (k = 1; k < 4; k++) p.push(p[k - 1] * t / k);
    return p.concat(1 - p[0] - p[1] - p[2] - p[3]);
  }
  function shares(each) {                                                   // the rain that puts `each` chains on a nitrogen atom on average
    var low = 0, high = 60, i, t;
    for (i = 0; i < 200; i++) {
      t = (low + high) / 2;
      if (rain(t).reduce(function (s, a, k) { return s + k * a; }, 0) < each) low = t; else high = t;
    }
    return rain(t);
  }
  function chains(x) { return shares(1 / x).map(function (a, k) { return 100 * k * a * x; }); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = chains(v.x), s = shares(1 / v.x);
      return { one: c[1], more: 100 - c[1], left: 100 * s[0], say: v.x < 1.5 ? "equal" : v.x < 9.5 ? "some" : "crowd" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], c = chains(v.x);
      [0, 20, 40, 60, 80, 100].forEach(function (a) { out.push(line("grid", X, Y - HIGH * a / 100, W - 14, Y - HIGH * a / 100), text("num", X - 6, Y - HIGH * a / 100 + 4, t.num(a, 0), "end")); });
      out.push(line("axis", X, Y, W - 14, Y), text("lab", 12, 22, vi ? "% số mạch" : "% of the chains", "start"));
      [1, 2, 3, 4].forEach(function (k) {
        var x = X + 98 * k - 45, h = HIGH * c[k] / 100, i, a, d;
        out.push('<rect x="' + (x - 28) + '" y="' + t.f2(Y - h) + '" width="56" height="' + t.f2(h) + '" stroke-width="1.6" fill="' + INK[k - 1] + '" fill-opacity="0.3" ' + ink("stroke", INK[k - 1]) + "/>");
        out.push(text("lab", x, Y - h - 7, t.num(c[k], 1)), text("symbol", x, Y + 32, "N", "middle", ' font-size="13" ' + ink("fill", INK[k - 1])));
        for (i = 0; i < k; i++) {                                           // the chains as short lines round N
          a = Math.PI * (k === 1 ? 0.5 : k === 2 ? i : k === 3 ? 0.5 + 2 * i / 3 : 0.25 + i / 2);
          d = [Math.cos(a), -Math.sin(a)];
          out.push(bar(x + 9 * d[0], Y + 27.5 + 9 * d[1], x + 18 * d[0], Y + 27.5 + 18 * d[1], INK[k - 1], 2.2));
        }
      });
      out.push(text("num", (X + W - 14) / 2, H - 8, vi ? "nitrogen với một, hai, ba, bốn mạch" : "nitrogen with one, two, three, four chains"));
      return out.join("");
    },
  };
})());
