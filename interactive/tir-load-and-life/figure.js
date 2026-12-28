/* M3, chapter 13: from the highest stress to the number of loads, by the fitted lines of two alloys. See figure.yaml. */
chbFigure("tir-load-and-life", (function () {
  var W = 480, H = 320, X0 = 50, X1 = 310, Y0 = 40, Y1 = 252, LOW = 3.5, TOP = 7.2, S0 = 150, S1 = 600, AL = "#1D4ED8", ST = "#374151", RED = "#B91C1C";
  var A = [1500.5586216230404, 0.15567041197668746], B = [1043.3315672948852, 0.0773734497374164], FLOOR = 330;
  function life(s, l) { return Math.pow(l[0] / s, 1 / l[1]); }
  function px(n) { return X0 + (X1 - X0) * (Math.log(n) / Math.LN10 - LOW) / (TOP - LOW); }
  function py(s) { return Y1 - (Y1 - Y0) * Math.log(s / S0) / Math.log(S1 / S0); }
  function f(x) { return String(Math.round(x * 100) / 100); }
  function word(x, y, s, side, colour) { return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (side || "middle") + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
  function seg(x0, y0, x1, y1, colour, wide, dash) { return '<line x1="' + f(x0) + '" y1="' + f(y0) + '" x2="' + f(x1) + '" y2="' + f(y1) + '" style="stroke:' + colour + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:5 4" : "") + '"/>'; }
  function count(n, vi) {
    var k = Math.round(n / 1000);
    if (n < 999500) return k + (vi ? " nghìn" : " thousand");
    return (vi ? String(Math.round(n / 1e5) / 10).replace(".", ",") : String(Math.round(n / 1e5) / 10)) + (vi ? " triệu" : " million");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = life(v.stress, A) / 1000;
      return { alloy: n, less: life(0.9 * v.stress, A) / 1000, say: v.stress < FLOOR ? (v.stress < 260 ? "low" : "middle") : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = m.alloy * 1000, y = py(v.stress), steel = v.stress >= FLOOR;
      [4, 5, 6, 7].forEach(function (p) {
        var x = px(Math.pow(10, p));
        out.push('<line class="grid" x1="' + f(x) + '" y1="' + Y0 + '" x2="' + f(x) + '" y2="' + Y1 + '"/>', word(x, Y1 + 17, ["10 000", "100 000", vi ? "1 triệu" : "1 million", vi ? "10 triệu" : "10 million"][p - 4]));
      });
      [150, 200, 300, 400, 600].forEach(function (s) { out.push('<line class="grid" x1="' + X0 + '" y1="' + f(py(s)) + '" x2="' + X1 + '" y2="' + f(py(s)) + '"/>', word(X0 - 6, py(s) + 4, String(s), "end")); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y1 + '" x2="' + X1 + '" y2="' + Y1 + '"/>', '<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      out.push(word(8, 22, vi ? "ứng suất lớn nhất, MPa" : "highest stress, MPa", "start"), word((X0 + X1) / 2, Y1 + 42, vi ? "số lần tải đến khi gãy" : "loads until the bar breaks"));
      out.push(seg(px(life(400, A)), py(400), px(life(165, A)), py(165), AL, 2.5), seg(px(life(540, B)), py(540), px(life(327.5, B)), py(327.5), ST, 2.5));
      out.push(word(px(420000), py(232), vi ? "hợp kim nhôm" : "aluminium alloy", "start", AL), word(px(300000), py(445), vi ? "thép" : "steel", "start", ST));
      out.push(seg(X0, y, px(steel ? life(v.stress, B) : n), y, RED, 1.6), seg(px(n), y, px(n), Y1, RED, 1.4, true));
      out.push('<circle cx="' + f(px(n)) + '" cy="' + f(y) + '" r="5" style="fill:#fff;stroke:' + RED + ';stroke-width:2"/>');
      if (steel) out.push('<circle cx="' + f(px(life(v.stress, B))) + '" cy="' + f(y) + '" r="5" style="fill:#fff;stroke:' + RED + ';stroke-width:2"/>');
      out.push('<rect class="axis" x="326" y="52" width="146" height="196" rx="6" style="fill:none"/>', word(399, 76, v.stress + " MPa", "middle", RED));
      out.push(word(399, 106, vi ? "hợp kim nhôm" : "aluminium alloy", "middle", AL), word(399, 126, count(n, vi) + (vi ? " lần" : ""), "middle"));
      out.push(word(399, 166, vi ? "thép" : "steel", "middle", ST));
      if (steel) out.push(word(399, 186, count(life(v.stress, B), vi) + (vi ? " lần" : ""), "middle"));
      else out.push(word(399, 186, vi ? "không có số: ở mức" : "no number: no bar", "middle"), word(399, 204, vi ? "thấp như vậy không" : "of this series", "middle"), word(399, 222, vi ? "thanh nào gãy" : "broke so low", "middle"));
      return out.join("");
    },
  };
})());
