/* A3, chapter 12: a short tube with grains that holds two guests, one of them or nobody; see figure.yaml. */
chbFigure("hold-and-let-go", (function () {
  var W = 400, H = 290, BLUE = "#1D4ED8", ORANGE = "#C2410C", LIQUID = ["#DCE6FB", "#E5E7EB", "#EBE0FC"];
  var GRAINS = [], ON = [0, 9, 17, 3, 12, 22, 6, 20], ON2 = [1, 14, 5, 18, 10, 23, 8, 15];
  var LOW = [[128, 252], [160, 238], [196, 256], [232, 240], [262, 254], [146, 266], [214, 268], [250, 270]];
  var LOW2 = [[112, 238], [143, 250], [178, 252], [214, 246], [248, 240], [276, 240], [180, 270], [280, 268]];
  (function () {                                               // four rows of grains in the tube
    for (var j = 0; j < 4; j++) for (var i = 0; i < 6; i++) GRAINS.push([143 + 21 * i + (j % 2) * 10, 137 - 17 * j]);
  })();
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function guest(p) { return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="6.5" fill="' + BLUE + '" stroke="#1E3A8A" stroke-width="1"/>'; }
  function other(p) {
    return '<path d="M' + (p[0] - 6) + " " + (p[1] - 6) + "h12v12h-12zl0 12l12 -12\" fill=\"#FBE3D3\" stroke=\"" + ORANGE + '" stroke-width="1.6"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { guest: v.liquid < 3 ? 8 : 0, company: v.liquid < 2 ? 8 : 0, say: ["both", "one", "none"][v.liquid - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = LIQUID[v.liquid - 1], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      var wall = ' fill="none" stroke-width="2" style="stroke:var(--ink, #1a1a1a)"/>';
      out += '<path d="M129 38H271V168L207 176V212H193V176L129 168Z" fill="' + c + '"/><path d="M96 228H304V280H96Z" fill="' + c + '"/>';
      GRAINS.forEach(function (p) { out += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="9.6" fill="#F3E3C8" stroke="#A16207" stroke-width="1"/>'; });
      out += '<path d="M129 151H271M129 72H271" fill="none" stroke="#6B7280" stroke-width="2.4"/>';
      out += '<path d="M129 24V168L193 176V206M271 24V168L207 176V206"' + wall + '<path d="M96 210V280H304V210"' + wall;
      for (k = 0; k < 8; k++) {
        out += guest(m.guest ? GRAINS[ON[k]] : LOW[k]);
        out += other(m.company ? GRAINS[ON2[k]] : LOW2[k]);
      }
      out += text("num", 200, 58, (vi ? "chất lỏng " : "liquid ") + v.liquid);
      out += guest([20, 100]) + text("num", 32, 104, "X", "start") + other([20, 124]) + text("num", 32, 128, vi ? "đi cùng" : "company", "start");
      return out + text("num", 284, 112, vi ? "các hạt" : "grains", "start");
    },
  };
})());
