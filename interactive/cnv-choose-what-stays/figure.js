/* T2, chapter 5: a tank gets k times as long, and one thing stays. The rules are those of the function grow in figs/T2/_t2_05.py. */
chbFigure("cnv-choose-what-stays", (function () {
  var W = 440, H = 250, ZERO = 96, UNIT = 30, LEFT = 60, POWERS = [-2 / 3, -1, -2, 0];
  var NAMES = [[["power", "per litre"], ["công suất", "mỗi lít"]], [["speed of", "the tip"], ["tốc độ", "đầu cánh"]], [["Reynolds", "number"], ["số", "Reynolds"]], [["mixing", "time"], ["thời gian", "trộn"]], [["wall", "per litre"], ["thành bình", "mỗi lít"]]];

  function say(x, vi) {
    var s;
    if (x > 0.0095 && x < 9999) { s = String(Number(x.toPrecision(2))); } else {
      s = x.toExponential(1).replace("e", " × 10^").replace("+", "");
      s = s.replace(/\^(-?)(\d+)/, function (all, sign, n) { return (sign ? "⁻" : "") + n.replace(/\d/g, function (d) { return "⁰¹²³⁴⁵⁶⁷⁸⁹"[d]; }); });
    }
    return vi ? s.replace(".", ",") : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.size, n = Math.pow(k, POWERS[v.keep]);
      return { litres: k * k * k, turns: n, power: n * n * n * k * k, tip: n * k, number: n * k * k, time: 1 / n, wall: 1 / k, say: ["power", "tip", "number", "time"][v.keep] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k, x, y, d, all = [m.power, m.tip, m.number, m.time, m.wall];
      for (k = -4; k <= 2; k++) {
        out.push('<line class="' + (k === 0 ? "axis" : "grid") + '" x1="' + LEFT + '" y1="' + (ZERO - UNIT * k) + '" x2="430" y2="' + (ZERO - UNIT * k) + '"/>');
        out.push('<text class="num" x="' + (LEFT - 8) + '" y="' + (ZERO - UNIT * k + 4) + '" text-anchor="end">' + ["10⁻⁴", "10⁻³", vi ? "0,01" : "0.01", vi ? "0,1" : "0.1", "1", "10", "100"][k + 4] + "</text>");
      }
      for (i = 0; i < 5; i++) {
        x = LEFT + 28 + 75 * i; d = UNIT * Math.log(all[i]) / Math.LN10;
        if (Math.abs(d) < 0.01) {
          out.push('<circle class="dot-a" r="6" cx="' + x + '" cy="' + ZERO + '"/>');
        } else {
          out.push('<rect class="fill-a" x="' + (x - 15) + '" y="' + t.f2(d > 0 ? ZERO - d : ZERO) + '" width="30" height="' + t.f2(Math.abs(d)) + '"/>');
        }
        y = d > 0.01 ? ZERO - d - 5 : ZERO - 10;
        out.push('<text class="lab" x="' + x + '" y="' + t.f2(y) + '" text-anchor="middle">' + say(all[i], vi) + "</text>");
        out.push('<text class="num" x="' + x + '" y="230" text-anchor="middle">' + NAMES[i][vi ? 1 : 0][0] + '</text><text class="num" x="' + x + '" y="243" text-anchor="middle">' + NAMES[i][vi ? 1 : 0][1] + "</text>");
      }
      out.push('<text class="lab" x="10" y="15" text-anchor="start">' + (vi ? "gấp mấy lần" : "how many times") + "</text>");
      return out.join("");
    },
  };
})());
