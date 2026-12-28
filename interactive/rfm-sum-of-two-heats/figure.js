/* T4, chapter 3: the heat of reforming, the heat of burning and their sum for an amount of oxygen; see figure.yaml. */
chbFigure("rfm-sum-of-two-heats", (function () {
  var W = 460, H = 290, TAKE = "#B45309", GIVE = "#C92A2A", SUM = "#495F7A", X0 = 56, X1 = 330, Y0 = 250, Y1 = 40, REFORM = 206.11, BURN = 802.34;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function X(x) { return X0 + (X1 - X0) * x; }
  function Y(q) { return Y0 - (Y0 - Y1) * (q + 450) / 700; }
  function take(x) { return REFORM * (1 - x / 2); }
  function give(x) { return -BURN * x / 2; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = take(v.oxygen), b = give(v.oxygen);
      return { take: a, give: b, sum: a + b, hydrogen: 4 - 2 * v.oxygen, say: a + b > 5 ? "fire" : a + b < -5 ? "over" : "even" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = X(v.oxygen);
      out += text(10, 20, vi ? "nhiệt đi vào khí, kJ" : "heat into the gas, kJ", "start");
      [-400, -200, 0, 200].forEach(function (q) { out += line(X0, Y(q), X1, Y(q), q === 0 ? "stroke-width:1.6" : "stroke-opacity:0.2") + text(X0 - 6, Y(q) + 4, String(q).replace("-", "−"), "end"); });
      out += line(X0, Y1, X0, Y0) + line(X0, Y0, X1, Y0);
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (n) { var s = n.toFixed(1); out += line(X(n), Y0, X(n), Y0 + 4) + text(X(n), Y0 + 17, vi ? s.replace(".", ",") : s); });
      [[take, TAKE, 2], [give, GIVE, 2], [function (n) { return take(n) + give(n); }, SUM, 3]].forEach(function (c) {
        out += '<line x1="' + X(0) + '" y1="' + Y(c[0](0)).toFixed(1) + '" x2="' + X(1) + '" y2="' + Y(c[0](1)).toFixed(1) + '" stroke="' + c[1] + '" stroke-width="' + c[2] + '"/>';
        out += '<circle cx="' + x.toFixed(1) + '" cy="' + Y(c[0](v.oxygen)).toFixed(1) + '" r="4.5" fill="' + c[1] + '"/>';
      });
      out += line(x, Y1, x, Y0, "stroke-dasharray:3 3;stroke-opacity:0.6");
      out += text(X1 + 8, Y(take(1)) + 4, vi ? "reforming thu" : "reforming takes", "start", TAKE) + text(X1 + 8, Y(take(1) + give(1)) + 4, vi ? "tổng cả hai" : "the sum of both", "start", SUM) + text(X1 + 8, Y(give(1)) + 4, vi ? "phản ứng cháy tỏa" : "burning gives", "start", GIVE);
      return out + text((X0 + X1) / 2, Y0 + 35, vi ? "oxygen, mol cho một mol methane" : "oxygen, moles for one mole of methane");
    },
  };
})());
