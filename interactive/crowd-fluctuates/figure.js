/* P2, chapter 5: coins that turn with the roll of a die. A small fixed random rule (Park and Miller) throws the dice. */
chbFigure("crowd-fluctuates", (function () {
  var W = 400, H = 220, ROUNDS = 40, SIZES = [0, 24, 240, 2400];
  var X0 = 176, X1 = 384, Y0 = 180, Y1 = 34;                          // the graph
  var kept = {};
  function run(v) {
    var key = [v.size, v.forth, v.back, v.run].join("/"), n = SIZES[v.size], x = 7919 * v.run + 13, i, r, k;
    if (kept[key]) return kept[key];
    function die() { x = x * 16807 % 2147483647; return x % 6 + 1; }
    for (i = 0; i < 20; i++) die();
    var coin = [], part = [0], turned = 0, tails = 0;
    for (i = 0; i < n; i++) coin.push(0);
    for (r = 0; r < ROUNDS; r++) {
      turned = 0;
      for (k = 0; k < n; k++) {
        if (die() <= (coin[k] ? v.back : v.forth)) { tails += coin[k] ? -1 : 1; coin[k] = 1 - coin[k]; turned++; }
      }
      part.push(tails / n);
    }
    return (kept[key] = { coin: coin, part: part, turned: turned });
  }
  function X(r) { return X0 + (X1 - X0) * r / ROUNDS; }
  function Y(q) { return Y0 - (Y0 - Y1) * q; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = run(v), sum = 0, i;
      for (i = 11; i <= ROUNDS; i++) sum += s.part[i];
      return { want: Math.round(1e4 * v.forth / (v.forth + v.back)) / 1e4, mean: Math.round(1e4 * sum / 30) / 1e4, turned: s.turned,
        say: ["", "few", "some", "many"][v.size] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = run(v), out = [], i;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 72, 20, vi ? "24 đồng xu đầu, vòng 40" : "the first 24 coins, round 40"));
      for (i = 0; i < 24; i++) {
        var x = 24 + 32 * (i % 4), y = 44 + 26 * Math.floor(i / 4);
        out.push('<circle class="' + (s.coin[i] ? "fill-a" : "gone") + '" cx="' + x + '" cy="' + y + '" r="9.5"/>');
      }
      out.push(text("num", 72, 206, vi ? "tô màu: mặt sấp" : "coloured: tails"));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 6) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [0, 10, 20, 30, 40].forEach(function (r) {
        out.push('<line class="tick" x1="' + X(r) + '" y1="' + Y0 + '" x2="' + X(r) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", X(r), Y0 + 15, r));
      });
      [0, 0.5, 1].forEach(function (q) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + Y(q) + '" x2="' + X0 + '" y2="' + Y(q) + '"/>');
        out.push(text("num", X0 - 6, Y(q) + 3.5, t.num(q, 1), "end"));
      });
      out.push(text("num", X1, Y0 + 30, vi ? "vòng" : "round", "end"));
      out.push(text("lab", X0 + 6, Y1 - 12, vi ? "phần mặt sấp" : "part of tails", "start"));
      out.push('<line class="ref" x1="' + X0 + '" y1="' + t.f2(Y(m.want)) + '" x2="' + X1 + '" y2="' + t.f2(Y(m.want)) + '"/>');
      out.push('<polyline class="path" fill="none" points="' + s.part.map(function (q, r) { return t.f2(X(r)) + "," + t.f2(Y(q)); }).join(" ") + '"/>');
      return out.join("");
    },
  };
})());
