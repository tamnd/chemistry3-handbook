/* P6, chapter 12: Perrin's fifty looks at two layers, one after the other; see figure.yaml. */
chbFigure("look-again", (function () {
  var W = 440, H = 270, WAY = "#1D4ED8", MANY = "#B45309", GREY = "#6B7280", X0 = 190, X1 = 420, Y0 = 214, HIGH = 150;
  var LOOKS = [[3, 2, 0, 3, 2, 2, 5, 3, 1, 2, 3, 1, 1, 0, 3, 3, 4, 3, 4, 4, 0, 3, 1, 3, 1, 4, 2, 2, 1, 3, 1, 1, 2, 2, 3, 0, 1, 3, 4, 3, 0, 2, 2, 1, 0, 2, 1, 3, 2, 4],
    [2, 1, 0, 0, 1, 1, 3, 1, 0, 0, 0, 2, 0, 0, 0, 0, 1, 2, 2, 0, 2, 1, 3, 3, 1, 0, 0, 0, 3, 0, 1, 0, 2, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 2, 4, 1, 0, 1, 0, 1]];
  var SPOTS = [[-28, -20], [24, -30], [4, 8], [-30, 30], [32, 26]];
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var seen = LOOKS[v.layer - 1].slice(0, v.looks), sum = 0, squares = 0, m;
      seen.forEach(function (n) { sum += n; });
      m = sum / v.looks;
      seen.forEach(function (n) { squares += (n - m) * (n - m); });
      return { mean: m, variance: squares / v.looks, say: v.looks < 8 ? "few" : v.looks < 30 ? "some" : v.layer === 1 ? "lower" : "upper" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], bars = [0, 0, 0, 0, 0, 0], top = 0, i, x, y, p = Math.exp(-m.mean), chance = [], now = LOOKS[v.layer - 1][v.looks - 1];
      var step = (X1 - X0) / 6, tick;
      function text(x, y, s, more) { out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '"' + (more || "") + ">" + s + "</text>"); }
      LOOKS[v.layer - 1].slice(0, v.looks).forEach(function (n) { bars[n]++; });
      for (i = 0; i < 6; i++) {
        chance.push(v.looks * p);
        p *= m.mean / (i + 1);
        top = Math.max(top, bars[i], chance[i]);
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the field of the microscope at this look
      text(82, 28, (vi ? "lần nhìn " : "look ") + v.looks, ' text-anchor="middle"');
      out.push('<circle cx="82" cy="112" r="66" fill="' + WAY + '" fill-opacity="0.07" stroke="currentColor" stroke-width="2"/>');
      for (i = 0; i < now; i++) {
        x = 82 + SPOTS[i][0] + 7 * Math.sin(v.looks * 2.1 + i);
        y = 112 + SPOTS[i][1] + 7 * Math.cos(v.looks * 1.3 + 2 * i);
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="6" fill="' + WAY + '"/>');
      }
      text(82, 200, (vi ? "số hạt: " : "grains: ") + now, ' text-anchor="middle"');
      text(82, 218, vi ? "vị trí hạt: tự vẽ" : "their places are invented", ' text-anchor="middle" font-size="9"');
      // how often each count came so far
      tick = top > 12 ? 5 : top > 5 ? 2 : 1;
      for (i = 0; i <= top; i += tick) {
        y = Y0 - HIGH * i / top;
        out.push('<line x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + X1 + '" y2="' + t.f2(y) + '" stroke="' + GREY + '" stroke-opacity="0.4" stroke-width="0.7"/>');
        text(X0 - 6, y + 4, i, ' text-anchor="end"');
      }
      for (i = 0; i < 6; i++) {
        x = X0 + step * (i + 0.5);
        if (bars[i]) out.push('<rect x="' + t.f2(x - 13) + '" y="' + t.f2(Y0 - HIGH * bars[i] / top) + '" width="26" height="' + t.f2(HIGH * bars[i] / top) + '" fill="' + WAY + '" fill-opacity="0.4" stroke="' + WAY + '"/>');
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(Y0 - HIGH * chance[i] / top) + '" r="4.5" fill="none" stroke="' + MANY + '" stroke-width="2.2"/>');
        text(x, Y0 + 16, i, ' text-anchor="middle"');
      }
      out.push('<line x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '" stroke="currentColor" stroke-width="1.4"/>');
      text(X0 - 16, 40, vi ? "số lần đếm được" : "how often");
      text(X1, 250, vi ? "số hạt trong một lần nhìn" : "grains in one look", ' text-anchor="end"');
      out.push('<circle cx="24" cy="246" r="4.5" fill="none" stroke="' + MANY + '" stroke-width="2.2"/>');
      text(36, 250, vi ? "ngẫu nhiên thuần túy" : "pure chance");
      return out.join("");
    }
  };
})());
