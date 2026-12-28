/* E4, chapter 10: three witnesses for the first lasting oxygen, called one after the other. Red beds after Shawwa 2024, old grains after the
   encyclopedia, sulfur after Farquhar 2000; the last step has the two ranges of the section. The still twin is in figs/E4/e4-10-witnesses.py. */
chbFigure("three-witnesses", (function () {
  var W = 430, H = 262, X0 = 112, X1 = 418, Y0 = 214;
  var DARK = "#3F3F46", RED = "#B4442B", GREY = "#9CA3AF";
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function box(x, y, w, h, hex, k) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(h) + '" fill-opacity="' + k + '" ' + ink("fill", hex) + "/>"; }
  function px(t) { return X0 + (X1 - X0) * (2800 - t) / 800; }
  var ROWS = [
    { y: 30, dark: 0, grey: 0, red: 2300, en: "red beds", vi: "tầng đỏ" },
    { y: 74, dark: 2400, grey: 0, red: 0, en: "old grains", vi: "hạt cổ" },
    { y: 118, dark: 2450, grey: 2090, red: 2090, en: "sulfur signal", vi: "tín hiệu sulfur" },
  ];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { width: [2800 - 2300, 2400 - 2300, 2450 - 2090, 2500 - 2220][v.n - 1], say: ["red", "grains", "sulfur", "all"][v.n - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], none = vi ? "không nói gì" : "says nothing", low = vi ? "ít oxygen" : "little oxygen";
      [2800, 2600, 2400, 2200, 2000].forEach(function (k) { out.push(line(px(k), 22, px(k), Y0 + 4, GREY, 0.5), text("num", px(k), Y0 + 17, t.num(k, 0))); });
      out.push(line(X0, Y0, X1, Y0, "#1a1a1a", 1), text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "triệu năm trước" : "millions of years ago"));
      ROWS.forEach(function (r, i) {
        if (i >= v.n) return;
        var now = i === v.n - 1 ? 1 : 0.7, y = r.y, mid = y + 19;
        out.push(text("lab", 6, mid, vi ? r.vi : r.en, "start"));
        out.push('<rect x="' + X0 + '" y="' + y + '" width="' + (X1 - X0) + '" height="28" fill="none" stroke-width="' + (now === 1 ? 1.6 : 0.8) + '" ' + ink("stroke", "#1a1a1a") + "/>");
        if (r.dark) out.push(box(X0, y, px(r.dark) - X0, 28, DARK, 0.35 * now), text("lab", (X0 + px(r.dark)) / 2, mid, low));
        if (r.grey) out.push(box(px(r.dark), y, px(r.grey) - px(r.dark), 28, GREY, 0.3), text("lab", (px(r.dark) + px(r.grey)) / 2, mid, vi ? "đâu đó ở đây" : "somewhere here"));
        if (r.red) out.push(box(px(r.red), y, X1 - px(r.red), 28, RED, 0.55 * now));
        if (r.red === 2300) out.push(text("lab", (px(2300) + X1) / 2, mid, "oxygen"), text("lab", (X0 + px(2300)) / 2, mid, none));
        if (!r.red) out.push(text("lab", (px(r.dark) + X1) / 2, mid, none));
      });
      if (v.n === 4) {
        out.push(text("lab", 6, 185, vi ? "mục này nói" : "the section says", "start"));
        out.push(box(px(2500), 170, px(2420) - px(2500), 22, RED, 0.35), box(px(2330), 170, px(2220) - px(2330), 22, RED, 0.8));
        out.push(text("lab", px(2460), 208, vi ? "đầu tiên" : "first"), text("lab", px(2275), 208, vi ? "lâu bền" : "lasting"));
      }
      return out.join("");
    },
  };
})());
