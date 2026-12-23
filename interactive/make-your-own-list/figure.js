/* I1, chapter 14: twelve elements in the order that three weights give; see figure.yaml. The still picture is make-your-own-list in figs/I1/i1-14-critical.py. */
chbFigure("make-your-own-list", (function () {
  var W = 460, H = 256, X0 = 74, PER = 32;
  // symbol, concentration H of the producers in 2024, coming along (0 to 1), hard to replace (0 to 3)
  var ROWS = [["Al", 0.3721, 0, 0], ["P", 0.2451, 0, 3], ["S", 0.0937, 1, 3], ["Li", 0.2303, 0, 1], ["Ga", 0.9688, 1, 2], ["He", 0.3249, 1, 2], ["F", 0.4228, 0, 1], ["Sb", 0.3793, 0.5, 0], ["Sn", 0.1318, 0, 0], ["In", 0.5306, 1, 1], ["I", 0.5245, 0.5, 3], ["K", 0.1778, 0, 3]];
  var HUE = { Ga: "#1D4ED8", S: "#BE123C", I: "#6D28D9", Al: "#B45309" };
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function marks(v) {
    var sum = v.few + v.along + v.hard;
    return ROWS.map(function (r) { return { s: r[0], m: sum ? 10 * (v.few * r[1] + v.along * r[2] + v.hard * r[3] / 3) / sum : 0 }; });
  }
  function place(list, s) {
    var m = list.filter(function (r) { return r.s === s; })[0].m;
    return 1 + list.filter(function (r) { return r.m > m + 1e-9; }).length;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var list = marks(v), first = list.filter(function (r) { return place(list, r.s) === 1; });
      return { top: first[0].m, sulfur: place(list, "S"), aluminium: place(list, "Al"),
        say: v.few + v.along + v.hard === 0 ? "none" : first.length > 1 ? "tie" : { Ga: "gallium", S: "sulfur", I: "iodine" }[first[0].s] };
    },
    draw: function (v, m, t) {
      var list = marks(v).sort(function (a, b) { return b.m - a.m; }), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      list.forEach(function (r, i) {
        var y = 8 + 20 * i, hex = HUE[r.s] || "#6B7280";
        out.push(text("lab", 26, y + 13, place(list, r.s), "end"), text("num", 52, y + 13, r.s));
        out.push('<rect x="' + X0 + '" y="' + (y + 2) + '" width="' + t.f2(Math.max(1, PER * r.m)) + '" height="14" fill="' + hex + '" fill-opacity="0.45" stroke="' + hex + '" stroke-width="1"/>');
        out.push(text("num", t.f2(X0 + PER * r.m + 8), y + 13, t.num(r.m, 1), "start"));
      });
      out.push('<path class="axis" d="M' + X0 + " 4V" + (H - 6) + '"/>');
      return out.join("");
    },
  };
})());
