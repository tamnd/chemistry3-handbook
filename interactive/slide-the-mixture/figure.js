/* B1, chapter 10: the turn of light of a solution of glucose against the share of alpha. The still picture is figs/B1/b1-10-slide-the-mixture.py. */
chbFigure("slide-the-mixture", (function () {
  var W = 440, H = 270, X0 = 52, Y0 = 226, PX = 300, PY = 1.6, A = 112.2, B = 18.7, END = 52.6, RT = 2.479, ALPHA = "#B45309", BETA = "#1D4ED8", GREEN = "#4D7C0F";
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.share / 100, turn = B + (A - B) * x, last = Math.round(100 * (END - B) / (A - B));
      return { turn: turn, energy: RT * Math.log((1 - x) / x), say: v.share === last ? "end" : v.share === 50 ? "half" : v.share < last ? "less" : "more" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function at(x, y) { return [X0 + PX * x, Y0 - PY * y]; }
      function text(x, y, s, anchor, colour) { return '<text class="lab" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
      function line(a, b, cls, more) { return '<line' + (cls ? ' class="' + cls + '"' : "") + ' x1="' + f2(a[0]) + '" y1="' + f2(a[1]) + '" x2="' + f2(b[0]) + '" y2="' + f2(b[1]) + '"' + (more || "") + "/>"; }
      function dot(p, r, colour) { return '<circle cx="' + f2(p[0]) + '" cy="' + f2(p[1]) + '" r="' + r + '" fill="' + colour + '"/>'; }
      [40, 80, 120].forEach(function (y) { out += line(at(0, y), at(1, y), "grid") + text(X0 - 8, at(0, y)[1] + 4, String(y), "end"); });
      out += line(at(0, 0), at(1.03, 0), "axis") + line(at(0, 0), at(0, 126), "axis") + text(X0 - 8, Y0 + 4, "0", "end");
      [0, 50, 100].forEach(function (x) { out += line(at(x / 100, 0), [at(x / 100, 0)[0], Y0 + 4], "axis") + text(at(x / 100, 0)[0], Y0 + 17, String(x), "middle"); });
      out += text(at(0.5, 0)[0], Y0 + 36, vi ? "phần α, %" : "share of α, %", "middle") + text(12, 16, vi ? "góc quay của ánh sáng, độ" : "turn of light, degrees", "start");
      var x = v.share / 100, p = at(x, m.turn), e = at((END - B) / (A - B), END), thick = ' stroke-width="2.4" stroke="';
      out += line(at(0, END), at(1, END), "", ' stroke-width="1.2" stroke-dasharray="5 4" stroke="' + GREEN + '"') + text(at(1, END)[0] + 8, e[1] + 4, vi ? "điểm cuối" : "the end", "start", GREEN);
      out += line(at(0, B), at(1, A), "", thick + '#6B7280"') + dot(at(0, B), 4, BETA) + dot(at(1, A), 4, ALPHA);
      out += text(X0, Y0 + 36, vi ? "β tinh khiết" : "pure β", "middle", BETA) + text(X0 + PX, Y0 + 36, vi ? "α tinh khiết" : "pure α", "middle", ALPHA);
      out += line(at(x, 0), p, "", ' stroke-width="1.6" stroke="#BE123C"') + line(p, at(0, m.turn), "", ' stroke-width="1.6" stroke="#BE123C"');
      if (Math.abs(p[1] - e[1]) > 9) {
        var s = p[1] < e[1] ? 1 : -1, y = e[1] - 3 * s;
        out += '<path fill="none" stroke="' + GREEN + '" stroke-width="2" d="M' + f2(p[0] + 14) + " " + f2(p[1] + 4 * s) + "V" + f2(y) + "m-4 " + f2(-6 * s) + "l4 " + f2(6 * s) + "l4 " + f2(-6 * s) + '"/>';
      }
      return out + dot(p, 6, "#BE123C") + dot(e, 3, GREEN);
    },
  };
})());
