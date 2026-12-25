/* M1, chapter 10: the chains of two flasks after each of ten steps. See figure.yaml. */
chbFigure("living-or-dying", (function () {
  var W = 420, H = 236, ZERO = 200, UNIT = 4.4, BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280";
  // the lengths of the forty chains on the left after each step, and the chains on the right in the order of their birth
  var LEFT = [
    [0,0,1,0,0,1,0,1,2,1,0,1,2,1,1,2,3,1,0,3,1,1,1,0,1,1,1,0,2,1,0,0,2,1,2,1,2,1,1,1],
    [1,0,2,1,1,3,1,2,4,1,0,1,4,3,2,2,7,1,2,5,2,2,3,0,1,2,1,1,2,2,1,1,6,1,3,1,3,2,1,2],
    [1,1,3,1,2,4,1,4,6,2,1,2,6,4,3,2,8,1,2,7,2,4,4,0,1,5,1,2,2,4,2,2,6,4,4,5,5,2,2,2],
    [1,2,4,2,3,4,2,5,6,6,3,2,7,5,4,3,10,2,5,8,2,6,4,1,3,6,3,3,2,5,3,2,6,5,5,6,6,4,2,2],
    [2,2,5,2,3,5,3,5,6,9,5,3,8,7,5,3,12,2,5,11,3,6,4,1,4,7,5,5,5,7,4,2,7,6,6,8,6,5,4,2],
    [2,4,6,4,5,5,5,5,6,10,5,3,11,10,5,5,13,3,5,13,4,7,4,3,5,7,5,6,7,9,4,2,8,6,7,9,7,5,8,2],
    [2,5,6,6,6,6,6,7,7,10,6,5,11,11,5,6,13,3,5,13,8,7,6,3,6,9,7,8,7,9,4,5,10,7,8,9,8,6,10,4],
    [3,6,8,8,7,6,7,9,9,10,9,6,15,11,6,7,15,3,5,14,9,8,7,3,6,11,10,9,8,9,4,6,10,9,8,10,8,6,10,5],
    [4,7,11,8,7,7,9,10,9,12,9,6,16,14,6,9,16,3,5,16,10,9,8,3,7,11,11,9,10,9,6,7,11,9,11,11,10,9,10,5],
    [4,8,12,8,9,7,12,11,9,14,10,6,17,14,9,9,17,4,6,17,12,10,9,5,7,11,12,11,11,10,7,8,12,9,13,11,12,10,10,7]];
  var RIGHT = [3,10,1,22,7,7,1,19,31,2,11,4,22,22,6,12,2,21,1,2,13,32,3,11,1,5,12,28,2,2,20,5,2,2,33,1,5,7,5,5];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function width(list) {
    var a = 0, b = 0;
    list.forEach(function (n) { a += n; b += n * n; });
    return { mean: a / list.length, d: b * list.length / (a * a) };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.max(1, Math.min(10, Math.round(v.n))), a = width(LEFT[n - 1]), b = width(RIGHT.slice(0, 4 * n));
      return { leftmean: a.mean, leftwidth: a.d, rightmean: b.mean, rightwidth: b.d, say: n === 1 ? "first" : n === 10 ? "last" : "way" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.max(1, Math.min(10, Math.round(v.n))), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, words, where) { return '<text class="lab" text-anchor="' + (where || "middle") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"; }
      [0, 10, 20, 30].forEach(function (k) {
        var y = ZERO - UNIT * k;
        out.push('<line x1="30" y1="' + t.f2(y) + '" x2="414" y2="' + t.f2(y) + '" style="stroke-width:' + (k ? 0.8 : 1.6) + ";stroke-opacity:" + (k ? 0.4 : 1) + ";" + ink("stroke", GREY) + '"/>', text(25, y + 5, String(k), "end"));
      });
      [[34, LEFT[n - 1], BLUE, 0.6], [228, RIGHT.slice(0, 4 * n), ORANGE, 0.35]].forEach(function (side) {
        side[1].forEach(function (k, i) {
          if (k) out.push('<rect x="' + t.f2(side[0] + 4.6 * i) + '" y="' + t.f2(ZERO - UNIT * k) + '" width="3.6" height="' + t.f2(UNIT * k) + '" style="stroke-width:.6;fill-opacity:' + side[3] + ";" + ink("fill", side[2]) + ";" + ink("stroke", side[2]) + '"/>');
        });
      });
      out.push(text(126, 24, vi ? "cùng bắt đầu một lúc" : "all begin together"), text(320, 24, vi ? "mỗi bước bốn mạch mới" : "four new ones in each step"));
      out.push(text(126, 222, vi ? "bốn mươi mạch" : "forty chains"), text(320, 222, vi ? "số mạch: " + 4 * n : "chains: " + 4 * n));
      return out.join("");
    }
  };
})());
