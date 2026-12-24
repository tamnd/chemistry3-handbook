/* T1, chapter 3: water leaves the juice, the sugar stays, and its share goes up slowly and then steeply; see figure.yaml. */
chbFigure("mbl-evaporate-slider", (function () {
  var W = 460, H = 280, ALL = 1000, SUGAR = 150, INK = "#9D174D", BLUE = "#1F6FB8", X0 = 46, WIDE = 400, BASE = 246, TALL = 126;
  function share(lost) { return 100 * SUGAR / (ALL - lost); }
  function px(lost) { return X0 + WIDE * lost / 800; }
  function py(pc) { return BASE - TALL * pc / 70; }
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (extra || "") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = share(v.lost);
      return { left: ALL - v.lost, share: w, next: share(v.lost + 10) - w, say: v.lost < 400 ? "slow" : v.lost < 700 ? "half" : "steep" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k = WIDE / ALL, s = SUGAR * k, w = (m.left - SUGAR) * k, p = "";
      out += text(X0, 16, vi ? "còn lại trong thiết bị" : "what is left in the vessel", "start");
      out += '<rect x="' + X0 + '" y="24" width="' + s + '" height="34" fill="' + INK + '" fill-opacity="0.5"/><rect x="' + (X0 + s) + '" y="24" width="' + w.toFixed(1) + '" height="34" fill="' + BLUE + '" fill-opacity="0.3"/>';
      out += '<rect class="axis" x="' + X0 + '" y="24" width="' + WIDE + '" height="34" style="stroke-opacity:0.4"/><rect class="axis" x="' + X0 + '" y="24" width="' + (s + w).toFixed(1) + '" height="34" style="stroke-width:1.6"/>';
      out += text(X0 + s / 2, 74, vi ? "đường" : "sugar") + text(X0 + s + Math.max(w / 2, 20), 74, vi ? "nước" : "water");
      if (v.lost > 210) out += text(X0 + s + w + (WIDE - s - w) / 2, 45, vi ? "đã bay hơi" : "gone as steam");
      [0, 20, 40, 60].forEach(function (a) { out += '<line class="axis" x1="' + X0 + '" x2="' + (X0 + WIDE) + '" y1="' + py(a) + '" y2="' + py(a) + '" style="stroke-opacity:' + (a ? 0.2 : 1) + '"/>' + text(X0 - 6, py(a) + 4, String(a), "end"); });
      [0, 200, 400, 600, 800].forEach(function (a) { out += '<line class="axis" x1="' + px(a) + '" x2="' + px(a) + '" y1="' + BASE + '" y2="' + (BASE + 4) + '"/>' + text(px(a), BASE + 16, String(a), a === 800 ? "end" : "middle"); });
      out += text(X0, 104, vi ? "phần trăm đường" : "sugar, percent", "start") + text(X0 + WIDE / 2, BASE + 31, vi ? "nước đã lấy ra, kg" : "water taken out, kg");
      for (var a = 0; a <= 769; a += a < 760 ? 10 : 9) p += (a ? "L" : "M") + px(a).toFixed(1) + " " + py(share(a)).toFixed(1);
      out += '<path d="' + p + '" fill="none" stroke="' + INK + '" stroke-width="2.4"/>';
      var x = px(v.lost), y = py(m.share), label = vi ? m.share.toFixed(1).replace(".", ",") : m.share.toFixed(1);
      out += '<line class="axis" x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="' + BASE + '" y2="' + y.toFixed(1) + '" style="stroke-opacity:0.5"/><circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6" fill="' + BLUE + '"/>';
      return out + text(v.lost < 60 ? x + 4 : x - 10, y - 10, label, v.lost < 60 ? "start" : "end", ";font-weight:bold");
    },
  };
})());
