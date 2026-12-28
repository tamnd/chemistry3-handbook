/* E4, chapter 5: how many times richer than its rock a batch of melt is. See figure.yaml. */
chbFigure("enrichment-against-share", (function () {
  var W = 440, H = 290, LEFT = 58, RIGHT = 425, TOP = 34, LOW = 236;
  function rich(F, D) { return 1 / (D + F * (1 - D)); }
  function X(f) { return LEFT + f / 100 * (RIGHT - LEFT); }
  function Y(r) { return LOW - (Math.log(r) / Math.LN10 + 1) / 4 * (LOW - TOP); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var D = Math.pow(10, v.power), F = v.share / 100;
      return { d: D, rich: rich(F, D), first: 1 / D, limit: 1 / F,
        say: v.power === -1 && v.share === 10 ? "start" : v.power === 0 ? "flat" : v.power > 0 ? "poorer" : F > D ? "share-decides" : "crystals-decide" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, ink = 'style="stroke:var(--ink, #1a1a1a)"';
      function word(x, y, s, anchor) { return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (anchor || "start") + '">' + s + "</text>"; }
      function curve(D, color, width, dash) {
        var d = [], f;
        for (f = 0; f <= 100; f += f < 5 ? 0.1 : 1) d.push(t.f2(X(f)) + "," + t.f2(Y(rich(f / 100, D))));
        return '<polyline points="' + d.join(" ") + '" fill="none" stroke="' + color + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + "/>";
      }
      [0.1, 1, 10, 100, 1000].forEach(function (r) {
        out.push('<line x1="' + LEFT + '" y1="' + t.f2(Y(r)) + '" x2="' + RIGHT + '" y2="' + t.f2(Y(r)) + '" stroke="#9CA3AF" stroke-width="0.5"/>');
        out.push(word(LEFT - 7, Y(r) + 4, r === 0.1 && vi ? "0,1" : r, "end"));
      });
      for (k = 0; k <= 100; k += 20) out.push('<line x1="' + t.f2(X(k)) + '" y1="' + LOW + '" x2="' + t.f2(X(k)) + '" y2="' + (LOW + 4) + '" ' + ink + "/>" + word(X(k), LOW + 18, k, "middle"));
      out.push('<line x1="' + LEFT + '" y1="' + LOW + '" x2="' + RIGHT + '" y2="' + LOW + '" ' + ink + ' stroke-width="1.1"/>');
      out.push(word(6, 15, vi ? "giàu hơn đá bao nhiêu lần, mô hình" : "times richer than the rock, model"));
      out.push(word((LEFT + RIGHT) / 2, LOW + 38, vi ? "phần nóng chảy, phần trăm" : "melted share in percent", "middle"));
      [0.01, 0.1, 1, 10].forEach(function (D) { out.push(curve(D, "#9CA3AF", 1.4, "5 4")); });
      out.push(curve(m.d, "#D97706", 2.8));
      out.push('<circle cx="' + t.f2(X(v.share)) + '" cy="' + t.f2(Y(m.rich)) + '" r="5" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.8"/>');
      return out.join("");
    }
  };
})());
