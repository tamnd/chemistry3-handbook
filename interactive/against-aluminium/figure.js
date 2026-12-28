/* E4, chapter 2: the enrichment factors of 24 elements for a friend that the reader chooses; see figure.yaml. */
chbFigure("against-aluminium", (function () {
  var W = 460, H = 270, HUE = { R: "#3F7D4E", I: "#6D4AA8", S: "#A67C00" }, X0 = 46;
  // symbol, ppm in the crust, ppm in the CI chondrite, class
  var E = [["U", 2.7, 0.0081, "R"], ["Ba", 425, 2.41, "R"], ["Sr", 375, 8.04, "R"], ["Rb", 90, 2.26, "R"], ["K", 20900, 544, "R"], ["W", 1.5, 0.101, "R"],
    ["Ti", 5700, 442, "R"], ["Al", 82300, 8470, "R"], ["Pb", 12.5, 2.61, "S"], ["Na", 23600, 4960, "R"], ["Ca", 41500, 9148, "R"], ["Si", 281500, 106600, "R"],
    ["O", 464000, 465700, "R"], ["Mn", 950, 1936, "R"], ["Cu", 55, 133, "S"], ["Ag", 0.07, 0.206, "S"], ["Fe", 56300, 185000, "I"], ["Mg", 23300, 95600, "R"],
    ["Zn", 70, 310, "S"], ["Co", 25, 514, "I"], ["Cr", 100, 2616, "R"], ["Au", 0.004, 0.15, "I"], ["Ni", 75, 11180, "I"], ["S", 260, 51800, "S"]];
  var FRIEND = [null, "Al", "Ti", "Mg"], NAME = ["none", "aluminium", "titanium", "magnesium"];
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" style="fill:' + hex + ";fill-opacity:" + full + ";stroke:" + ink(hex) + ';stroke-width:1.5"/>'; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function plain(s) { for (var i = 0; i < E.length; i++) if (E[i][0] === s) return E[i][1] / E[i][2]; return 1; }
  function factor(s, k) { return plain(s) / (FRIEND[k] ? plain(FRIEND[k]) : 1); }
  function py(p) { return 132 - 28.5 * Math.log(p) / Math.LN10; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { nickel: factor("Ni", v.friend), gold: factor("Au", v.friend), iron: factor("Fe", v.friend), say: NAME[v.friend] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      var ticks = ["0.0001", "0.001", "0.01", "0.1", "1", "10", "100", "1000"];
      for (k = -4; k <= 3; k++) out += line(X0, py(Math.pow(10, k)), 454, py(Math.pow(10, k)), k === 0 ? "var(--ink, #1a1a1a)" : "var(--rule, #9aa3af)", k === 0 ? 1.8 : 0.6) + text("num", X0 - 4, py(Math.pow(10, k)) + 4, vi ? ticks[k + 4].replace(".", ",") : ticks[k + 4], "end");
      E.forEach(function (e, i) {
        var x = X0 + 10 + 17 * i, p = factor(e[0], v.friend), y = py(p), hex = HUE[e[3]], me = e[0] === FRIEND[v.friend];
        out += line(x, py(1), x, y, ink(hex), 1.2);
        out += '<rect x="' + (x - (me ? 6 : 4)).toFixed(1) + '" y="' + (y - (me ? 6 : 4)).toFixed(1) + '" width="' + (me ? 12 : 8) + '" height="' + (me ? 12 : 8) + '" style="fill:' + ink(hex) + (me ? ";stroke:var(--ink, #1a1a1a);stroke-width:2" : "") + '"/>';
        out += text("lab", x, p >= 0.999 && !me ? y - 8 : y + 18, e[0]);
      });
      ["R", "S", "I"].forEach(function (c, i) {
        var x = 60 + 74 * i;
        out += '<rect x="' + x + '" y="224" width="9" height="9" style="fill:' + ink(HUE[c]) + '"/>' + text("lab", x + 14, 233, (vi ? ["đá", "lưu huỳnh", "sắt"] : ["rock", "sulfur", "iron"])[i], "start");
      });
      out += text("lab", 454, 24, v.friend === 0 ? (vi ? "vỏ : chondrite, chưa có chuẩn" : "crust : chondrite, no friend") : (vi ? "hệ số làm giàu, chuẩn là " : "enrichment factor, the friend is ") + FRIEND[v.friend], "end");
      return out + text("lab", 454, 264, vi ? "ô vuông có viền: nguyên tố làm chuẩn" : "framed square: the friend", "end");
    }
  };
})());
